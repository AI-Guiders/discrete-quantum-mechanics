#nullable enable
#r "D:\Experiments\Personal Cursor Folder\open\open-knowledge-format\src\OpenKnowledgeFormat\bin\Debug\net11.0\OpenKnowledgeFormat.dll"
#r "C:\Users\dkara\.nuget\packages\markdig\1.7.1\lib\net10.0\Markdig.dll"
#r "C:\Users\dkara\.nuget\packages\sharpyaml\3.18.0\lib\net8.0\SharpYaml.dll"

using System.Text;
using System.Text.Json;
using OpenKnowledgeFormat;

var repoRoot = Path.GetFullPath(Directory.GetCurrentDirectory());
var profilePath = Args.Count > 0
    ? Path.GetFullPath(Args[0])
    : Path.Combine(repoRoot, "research", "profile.json");
if (!File.Exists(profilePath))
{
    Console.Error.WriteLine($"Profile config not found: {profilePath}");
    Environment.Exit(1);
}

var sourceProfile = LoadSourceProfile(profilePath);
var researchRoot = Path.GetFullPath(Path.Combine(repoRoot, sourceProfile.ResearchDir));
var wikidataCachePath = string.IsNullOrWhiteSpace(sourceProfile.WikidataCache)
    ? ""
    : Path.GetFullPath(Path.Combine(repoRoot, sourceProfile.WikidataCache));

var wikidataByQid = LoadWikidataCache(wikidataCachePath);

// 1. Profile specialization: open-science-network/v1
var osnProfile = new KnowledgeProfile(
    "open-science-network/v1",
    extensionKeys: new[]
    {
        "okf_version", "osn_profile", "osn_kind", "code_ref",
        "formula_id", "hoare_pre", "hoare_post", "depends_on", "verified_by",
        "falsification", "source_url", "experiment_ref", "completeness", "open_questions",
        "plan", "verifies", "study_design", "equipment", "uncertainty", "dataset", "seed", "run_parameters",
        "language", "domain", "wikidata", "signature", "sort", "entity", "sort_m", "sort_t", "proves", "states", "solves", "kind", "verifier", "prover", "file", "theorem", "citation", "url"
    });

var sectionNames = new Dictionary<string, string>(StringComparer.Ordinal)
{
    ["theories"] = "Theories",
    ["entities"] = "Entities",
    ["definitions"] = "Definitions",
    ["operators"] = "Operators",
    ["claims"] = "Claims",
    ["proofs"] = "Proofs",
    ["problems"] = "Problems",
    ["statements"] = "Statements",
    ["solutions"] = "Solutions",
    ["plans"] = "Experiment Plans",
    ["next-steps"] = "Next Steps (Hypotheses)",
    ["diary"] = "Research Diary",
};

// 2. Scan bundle and auto-generate research/index.md via universal BundleIndex
var scan = BundleScanner.Default.Scan(researchRoot);
var sections = BundleIndex.BuildSections(
    scan.Concepts,
    groupBy: c =>
    {
        var norm = NormalizeRel(c.RelativePath);
        var slash = norm.IndexOf('/');
        var dir = slash > 0 ? norm[..slash] : "General";
        return sectionNames.TryGetValue(dir, out var label) ? label : dir;
    },
    includeDescriptions: true);

var rootIndexPath = Path.Combine(researchRoot, "index.md");
var existingRootIndex = File.Exists(rootIndexPath) ? File.ReadAllText(rootIndexPath, Encoding.UTF8) : null;
var renderedRootIndex = BundleIndex.Render(sections, isBundleRoot: true, existingRootIndexText: existingRootIndex);
File.WriteAllText(rootIndexPath, renderedRootIndex, new UTF8Encoding(false));

// 3. Validate OKF bundle under profile
var validator = new BundleValidator(profiles: new[] { osnProfile });
var validation = validator.Validate(researchRoot);
Console.WriteLine($"OKF v{validation.OkfVersion}: Files={validation.FilesChecked}, Concepts={validation.ConceptCount}, Errors={validation.ErrorCount}, Warnings={validation.WarningCount}");
foreach (var f in validation.Findings)
{
    Console.WriteLine($"  {f.Severity} {f.Code} [{f.RelativePath}:{f.Line}]: {f.Message}");
}
if (validation.ErrorCount > 0)
{
    Environment.Exit(1);
}

// 4. Parse all concept documents and build universal ConceptGraph
var docs = new Dictionary<string, ConceptDocument>(StringComparer.Ordinal);
var bodies = new Dictionary<string, string>(StringComparer.Ordinal);
foreach (var c in scan.Concepts)
{
    var relNorm = NormalizeRel(c.RelativePath);
    var fullPath = Path.Combine(researchRoot, relNorm.Replace('/', Path.DirectorySeparatorChar));
    var text = File.ReadAllText(fullPath, Encoding.UTF8);
    var doc = ConceptFormatReader.Default.Read(text);
    docs[relNorm] = doc;
    bodies[relNorm] = ExtractBody(text);
}

var graph = ConceptGraph.Build(docs, dependencyKey: "depends_on");
foreach (var (path, doc) in docs)
{
    var docSort = GetExt(doc, "sort");
    if (string.IsNullOrWhiteSpace(docSort)) continue;
    foreach (var guard in sourceProfile.SortPurityGuards)
    {
        if (!string.Equals(docSort, guard.SourceSort, StringComparison.Ordinal)) continue;
        foreach (var dep in graph.GetDependencies(path))
        {
            if (docs.TryGetValue(dep, out var depDoc))
            {
                var depSort = GetExt(depDoc, "sort");
                if (depSort is not null && guard.ForbiddenDependencySorts.Contains(depSort))
                {
                    Console.Error.WriteLine($"Sort purity error: '{path}' (sort: {docSort}) cannot depend on '{dep}' (sort: {depSort}).");
                    Environment.Exit(1);
                }
            }
        }
    }
}
var topoClaims = graph.TopologicalOrder((path, _) => path.StartsWith("claims/", StringComparison.Ordinal));

// 5. Render portal pages into configured output directories
foreach (var outputTarget in sourceProfile.Outputs)
{
    var outRoot = Path.GetFullPath(Path.Combine(repoRoot, outputTarget.Dir));
    var langCode = outputTarget.Lang;
    if (Directory.Exists(outRoot))
    {
        foreach (var existing in Directory.GetFiles(outRoot, "*.md", SearchOption.AllDirectories))
        {
            File.Delete(existing);
        }
    }

    for (var i = 0; i < topoClaims.Count; i++)
    {
        RenderConceptPage(outRoot, topoClaims[i], docs, bodies, graph, topoClaims, i, wikidataByQid, sourceProfile);
    }

    foreach (var rel in docs.Keys.OrderBy(k => k, StringComparer.Ordinal))
    {
        if (rel.StartsWith("claims/", StringComparison.Ordinal))
        {
            continue;
        }
        RenderConceptPage(outRoot, rel, docs, bodies, graph, topoClaims, null, wikidataByQid, sourceProfile);
    }

    WritePortalIndex(outRoot, langCode, docs, graph, topoClaims);
}

Console.WriteLine($"Generated {docs.Count} concept pages + index into configured outputs ({string.Join(", ", sourceProfile.Outputs.Select(o => o.Dir))}; DAG: {topoClaims.Count} claims).");

static string NormalizeRel(string p) => p.Replace('\\', '/').TrimStart('/');

static string ExtractBody(string text)
{
    var norm = text.Replace("\r\n", "\n");
    if (!norm.StartsWith("---\n", StringComparison.Ordinal))
    {
        return norm;
    }
    var end = norm.IndexOf("\n---\n", 4, StringComparison.Ordinal);
    return end >= 0 ? norm[(end + 5)..].TrimStart('\n') : norm;
}

static string? GetExt(ConceptDocument doc, string key) =>
    doc.Frontmatter?.Extensions is not null && doc.Frontmatter.Extensions.TryGetValue(key, out var val)
        ? val?.ToString()
        : null;

static IReadOnlyList<string> GetExtList(ConceptDocument doc, string key)
{
    if (doc.Frontmatter?.Extensions is null || !doc.Frontmatter.Extensions.TryGetValue(key, out var val) || val is null)
    {
        return Array.Empty<string>();
    }
    if (val is string s)
    {
        return string.IsNullOrWhiteSpace(s) ? Array.Empty<string>() : new[] { s };
    }
    if (val is System.Collections.IEnumerable seq)
    {
        var items = new List<string>();
        foreach (var item in seq)
        {
            var str = item?.ToString();
            if (!string.IsNullOrWhiteSpace(str))
            {
                items.Add(str);
            }
        }
        return items;
    }
    var fallback = val.ToString();
    return string.IsNullOrWhiteSpace(fallback) ? Array.Empty<string>() : new[] { fallback };
}

static string ResolveSourceUrl(string fileRef, SourceProfile profile)
{
    foreach (var m in profile.Mappings)
    {
        if (fileRef.StartsWith(m.Prefix, StringComparison.Ordinal))
        {
            var rel = m.StripPrefix ? fileRef[m.Prefix.Length..] : fileRef;
            return $"{m.BaseUrl}{rel}";
        }
    }
    return string.IsNullOrWhiteSpace(profile.DefaultFileBase) ? fileRef : $"{profile.DefaultFileBase}{fileRef}";
}

static string ResolveSourceLabel(string fileRef, SourceProfile profile)
{
    foreach (var m in profile.Mappings)
    {
        if (fileRef.StartsWith(m.Prefix, StringComparison.Ordinal) && !string.IsNullOrWhiteSpace(m.Label))
        {
            return m.Label;
        }
    }
    return profile.DefaultLabel;
}

static SourceProfile LoadSourceProfile(string path)
{
    using var doc = JsonDocument.Parse(File.ReadAllText(path, Encoding.UTF8));
    var root = doc.RootElement;
    var resDir = root.TryGetProperty("research_dir", out var rd) ? (rd.GetString() ?? "research") : "research";
    var wdCache = root.TryGetProperty("wikidata_cache", out var wc) ? (wc.GetString() ?? "") : "";
    var defBase = root.TryGetProperty("default_file_base", out var db) ? (db.GetString() ?? "") : "";
    var defLabel = root.TryGetProperty("default_label", out var dl) ? (dl.GetString() ?? "Источник") : "Источник";
    var passportTitle = root.TryGetProperty("passport_title", out var pt) ? (pt.GetString() ?? "Паспорт OKF / OSN") : "Паспорт OKF / OSN";

    var outputs = new List<OutputTarget>();
    if (root.TryGetProperty("outputs", out var outArr) && outArr.ValueKind == JsonValueKind.Array)
    {
        foreach (var item in outArr.EnumerateArray())
        {
            var dir = item.TryGetProperty("dir", out var dv) ? (dv.GetString() ?? "") : "";
            var lang = item.TryGetProperty("lang", out var lv) ? (lv.GetString() ?? "en") : "en";
            if (!string.IsNullOrWhiteSpace(dir))
            {
                outputs.Add(new OutputTarget(dir, lang));
            }
        }
    }

    var guards = new List<SortPurityGuard>();
    if (root.TryGetProperty("sort_purity_guards", out var guardArr) && guardArr.ValueKind == JsonValueKind.Array)
    {
        foreach (var item in guardArr.EnumerateArray())
        {
            var src = item.TryGetProperty("source_sort", out var sv) ? (sv.GetString() ?? "") : "";
            var forbidden = new HashSet<string>(StringComparer.Ordinal);
            if (item.TryGetProperty("forbidden_dependency_sorts", out var fv) && fv.ValueKind == JsonValueKind.Array)
            {
                foreach (var f in fv.EnumerateArray())
                {
                    var fs = f.GetString();
                    if (!string.IsNullOrWhiteSpace(fs)) forbidden.Add(fs);
                }
            }
            if (!string.IsNullOrWhiteSpace(src) && forbidden.Count > 0)
            {
                guards.Add(new SortPurityGuard(src, forbidden));
            }
        }
    }

    var list = new List<PrefixMapping>();
    if (root.TryGetProperty("file_prefix_mappings", out var arr) && arr.ValueKind == JsonValueKind.Array)
    {
        foreach (var item in arr.EnumerateArray())
        {
            var p = item.TryGetProperty("prefix", out var pv) ? (pv.GetString() ?? "") : "";
            var sp = item.TryGetProperty("strip_prefix", out var sv) && sv.GetBoolean();
            var bu = item.TryGetProperty("base_url", out var bv) ? (bv.GetString() ?? "") : "";
            var lb = item.TryGetProperty("label", out var lv) ? (lv.GetString() ?? "") : "";
            if (!string.IsNullOrWhiteSpace(p) && !string.IsNullOrWhiteSpace(bu))
            {
                list.Add(new PrefixMapping(p, sp, bu, lb));
            }
        }
    }
    return new SourceProfile(resDir, wdCache, defBase, defLabel, passportTitle, outputs, guards, list);
}

record PrefixMapping(string Prefix, bool StripPrefix, string BaseUrl, string Label);
record OutputTarget(string Dir, string Lang);
record SortPurityGuard(string SourceSort, HashSet<string> ForbiddenDependencySorts);
record SourceProfile(
    string ResearchDir,
    string WikidataCache,
    string DefaultFileBase,
    string DefaultLabel,
    string PassportTitle,
    IReadOnlyList<OutputTarget> Outputs,
    IReadOnlyList<SortPurityGuard> SortPurityGuards,
    IReadOnlyList<PrefixMapping> Mappings);

static string StripLeadingH1(string body)
{
    var lines = body.Replace("\r\n", "\n").Split('\n').ToList();
    if (lines.Count > 0 && lines[0].StartsWith("# ", StringComparison.Ordinal))
    {
        lines.RemoveAt(0);
        while (lines.Count > 0 && string.IsNullOrWhiteSpace(lines[0]))
        {
            lines.RemoveAt(0);
        }
    }
    return string.Join("\n", lines).Trim();
}

static string RelLink(string fromRel, string toRel)
{
    var fromDir = Path.GetDirectoryName(fromRel.Replace('/', Path.DirectorySeparatorChar)) ?? "";
    var rel = Path.GetRelativePath(
        string.IsNullOrEmpty(fromDir) ? "." : fromDir,
        toRel.Replace('/', Path.DirectorySeparatorChar));
    return rel.Replace('\\', '/');
}

static Dictionary<string, (string Label, string MathWorld, string Eom, string ProofWiki, string Nlab, string Bre)> LoadWikidataCache(string path)
{
    var map = new Dictionary<string, (string, string, string, string, string, string)>(StringComparer.Ordinal);
    if (!File.Exists(path)) return map;
    using var doc = JsonDocument.Parse(File.ReadAllText(path, Encoding.UTF8));
    foreach (var prop in doc.RootElement.EnumerateObject())
    {
        var el = prop.Value;
        var qid = el.TryGetProperty("qid", out var q) ? q.GetString() ?? "" : "";
        if (string.IsNullOrWhiteSpace(qid) || map.ContainsKey(qid)) continue;
        var labelRu = el.TryGetProperty("label_ru", out var lr) ? lr.GetString() ?? "" : "";
        var labelEn = el.TryGetProperty("label_en", out var le) ? le.GetString() ?? "" : "";
        var label = !string.IsNullOrWhiteSpace(labelRu) ? labelRu : labelEn;
        var mw = el.TryGetProperty("mathworld_id", out var m) ? m.GetString() ?? "" : "";
        var eom = el.TryGetProperty("eom_id", out var e) ? e.GetString() ?? "" : "";
        var pw = el.TryGetProperty("proofwiki_id", out var p) ? p.GetString() ?? "" : "";
        var nl = el.TryGetProperty("nlab_id", out var n) ? n.GetString() ?? "" : "";
        var bre = el.TryGetProperty("bre_id", out var b) ? b.GetString() ?? "" : "";
        map[qid] = (label, mw, eom, pw, nl, bre);
    }
    return map;
}

static void RenderConceptPage(
    string outRoot,
    string rel,
    IReadOnlyDictionary<string, ConceptDocument> docs,
    IReadOnlyDictionary<string, string> bodies,
    ConceptGraph graph,
    IReadOnlyList<string> topoClaims,
    int? topoIndex,
    IReadOnlyDictionary<string, (string Label, string MathWorld, string Eom, string ProofWiki, string Nlab, string Bre)> wikidataByQid,
    SourceProfile sourceProfile)
{
    var doc = docs[rel];
    var fm = doc.Frontmatter!;
    var title = fm.Title ?? rel;
    var kind = GetExt(doc, "osn_kind") ?? fm.Type ?? "Note";
    var status = fm.Status ?? "draft";
    var lang = GetExt(doc, "language") ?? "ru-RU";
    var dom = GetExt(doc, "domain");
    var domStr = string.IsNullOrWhiteSpace(dom) ? "" : $" · **Домен:** `{dom}`";
    var sortVal = GetExt(doc, "sort");
    var sortStr = string.IsNullOrWhiteSpace(sortVal) ? "" : $" · **Сорт:** `{sortVal}`";

    var lines = new List<string>
    {
        $"# {title}",
        "",
        $"!!! info \"{sourceProfile.PassportTitle}\"",
        $"    - **Тип:** `{fm.Type}` (`{kind}`){domStr}{sortStr} · **Статус:** `{status}` · **Язык:** `{lang}`"
    };

    var sig = GetExt(doc, "signature");
    if (!string.IsNullOrWhiteSpace(sig))
    {
        lines.Add($"    - **Сигнатура:** `{sig}`");
    }

    var provesRef = GetExt(doc, "proves");
    if (!string.IsNullOrWhiteSpace(provesRef) && docs.TryGetValue(provesRef, out var provesDoc))
    {
        lines.Add($"    - **Доказывает:** [{provesDoc.Frontmatter!.Title}]({RelLink(rel, provesRef)})");
    }

    var statesRef = GetExt(doc, "states");
    if (!string.IsNullOrWhiteSpace(statesRef) && docs.TryGetValue(statesRef, out var statesDoc))
    {
        lines.Add($"    - **Формулирует:** [{statesDoc.Frontmatter!.Title}]({RelLink(rel, statesRef)})");
    }

    var solvesRef = GetExt(doc, "solves");
    if (!string.IsNullOrWhiteSpace(solvesRef) && docs.TryGetValue(solvesRef, out var solvesDoc))
    {
        lines.Add($"    - **Решает:** [{solvesDoc.Frontmatter!.Title}]({RelLink(rel, solvesRef)})");
    }

    var verifiesRef = GetExt(doc, "verifies");
    if (!string.IsNullOrWhiteSpace(verifiesRef) && docs.TryGetValue(verifiesRef, out var verifiesDoc))
    {
        lines.Add($"    - **Проверяет:** [{verifiesDoc.Frontmatter!.Title}]({RelLink(rel, verifiesRef)})");
    }

    var planRef = GetExt(doc, "plan");
    if (!string.IsNullOrWhiteSpace(planRef) && docs.TryGetValue(planRef, out var planDoc))
    {
        lines.Add($"    - **План эксперимента:** [{planDoc.Frontmatter!.Title}]({RelLink(rel, planRef)})");
    }

    var proofKind = GetExt(doc, "kind");
    if (!string.IsNullOrWhiteSpace(proofKind))
    {
        var kindLabel = !string.IsNullOrWhiteSpace(solvesRef)
            ? "Вид решения"
            : (!string.IsNullOrWhiteSpace(statesRef) ? "Вид постановки" : "Вид доказательства");
        lines.Add($"    - **{kindLabel}:** `{proofKind}`");
    }

    var verifier = GetExt(doc, "prover") ?? GetExt(doc, "verifier");
    if (!string.IsNullOrWhiteSpace(verifier))
    {
        lines.Add($"    - **Прувер / верификатор:** `{verifier}`");
    }

    var fileRefs = GetExtList(doc, "file");
    if (fileRefs.Count == 1)
    {
        var fileRef = fileRefs[0];
        lines.Add($"    - **Файл:** [`{fileRef}`]({ResolveSourceUrl(fileRef, sourceProfile)})");
    }
    else if (fileRefs.Count > 1)
    {
        var links = string.Join(" · ", fileRefs.Select(f => $"[`{f}`]({ResolveSourceUrl(f, sourceProfile)})"));
        lines.Add($"    - **Файлы:** {links}");
    }

    var theoremRef = GetExt(doc, "theorem");
    if (!string.IsNullOrWhiteSpace(theoremRef))
    {
        lines.Add($"    - **Теорема:** `{theoremRef}`");
    }

    var citation = GetExt(doc, "citation");
    if (!string.IsNullOrWhiteSpace(citation))
    {
        lines.Add($"    - **Публикация:** {citation}");
    }

    var extUrl = GetExt(doc, "url");
    if (!string.IsNullOrWhiteSpace(extUrl))
    {
        lines.Add($"    - **Внешняя ссылка:** [{extUrl}]({extUrl})");
    }

    var falsification = GetExt(doc, "falsification");
    if (!string.IsNullOrWhiteSpace(falsification))
    {
        lines.Add($"    - **Критерий фальсификации:** {falsification}");
    }

    var studyDesign = GetExt(doc, "study_design");
    if (!string.IsNullOrWhiteSpace(studyDesign))
    {
        lines.Add($"    - **Дизайн (DoE):** `{studyDesign}`");
    }

    var equipment = GetExt(doc, "equipment");
    if (!string.IsNullOrWhiteSpace(equipment))
    {
        lines.Add($"    - **Оборудование:** {equipment}");
    }

    var uncertainty = GetExt(doc, "uncertainty");
    if (!string.IsNullOrWhiteSpace(uncertainty))
    {
        lines.Add($"    - **Погрешность / мера согласия:** {uncertainty}");
    }

    var dataset = GetExt(doc, "dataset");
    if (!string.IsNullOrWhiteSpace(dataset))
    {
        lines.Add($"    - **Набор данных:** `{dataset}`");
    }

    var seed = GetExt(doc, "seed");
    if (!string.IsNullOrWhiteSpace(seed))
    {
        lines.Add($"    - **Сид / старт:** `{seed}`");
    }

    var expParams = GetExt(doc, "run_parameters");
    if (!string.IsNullOrWhiteSpace(expParams))
    {
        lines.Add($"    - **Параметры прогона:** `{expParams}`");
    }

    var entityRef = GetExt(doc, "entity");
    if (!string.IsNullOrWhiteSpace(entityRef) && docs.TryGetValue(entityRef, out var entityDoc))
    {
        lines.Add($"    - **Сущность:** [{entityDoc.Frontmatter!.Title}]({RelLink(rel, entityRef)})");
        var mySort = GetExt(doc, "sort");
        var twinKey = string.Equals(mySort, "M", StringComparison.Ordinal) ? "sort_t"
            : string.Equals(mySort, "T", StringComparison.Ordinal) ? "sort_m" : null;
        var twinRef = twinKey is not null ? GetExt(entityDoc, twinKey) : null;
        if (!string.IsNullOrWhiteSpace(twinRef) && docs.TryGetValue(twinRef, out var twinDoc))
        {
            var twinSortLabel = string.Equals(mySort, "M", StringComparison.Ordinal) ? "T" : "M";
            lines.Add($"    - **Парный сорт ({twinSortLabel}):** [{twinDoc.Frontmatter!.Title}]({RelLink(rel, twinRef)})");
        }
    }

    var sortMRef = GetExt(doc, "sort_m");
    if (!string.IsNullOrWhiteSpace(sortMRef) && docs.TryGetValue(sortMRef, out var sortMDoc))
    {
        lines.Add($"    - **Представление в сорте M:** [{sortMDoc.Frontmatter!.Title}]({RelLink(rel, sortMRef)})");
    }

    var sortTRef = GetExt(doc, "sort_t");
    if (!string.IsNullOrWhiteSpace(sortTRef) && docs.TryGetValue(sortTRef, out var sortTDoc))
    {
        lines.Add($"    - **Представление в сорте T:** [{sortTDoc.Frontmatter!.Title}]({RelLink(rel, sortTRef)})");
    }

    var wikidata = GetExt(doc, "wikidata");
    if (!string.IsNullOrWhiteSpace(wikidata))
    {
        if (wikidataByQid.TryGetValue(wikidata, out var wd))
        {
            var labelText = string.IsNullOrWhiteSpace(wd.Label) ? wikidata : $"{wd.Label} (`{wikidata}`)";
            var refs = new List<string> { $"[{labelText}](https://www.wikidata.org/wiki/{wikidata})" };
            if (!string.IsNullOrWhiteSpace(wd.MathWorld))
                refs.Add($"[MathWorld](https://mathworld.wolfram.com/{wd.MathWorld}.html)");
            if (!string.IsNullOrWhiteSpace(wd.Eom))
                refs.Add($"[EoM](https://encyclopediaofmath.org/wiki/{wd.Eom})");
            if (!string.IsNullOrWhiteSpace(wd.ProofWiki))
                refs.Add($"[ProofWiki](https://proofwiki.org/wiki/{wd.ProofWiki})");
            if (!string.IsNullOrWhiteSpace(wd.Nlab))
                refs.Add($"[nLab](https://ncatlab.org/nlab/show/{Uri.EscapeDataString(wd.Nlab)})");
            if (!string.IsNullOrWhiteSpace(wd.Bre))
                refs.Add($"[БРЭ](https://bigenc.ru/c/{wd.Bre})");
            lines.Add($"    - **Wikidata / Справочники:** {string.Join(" · ", refs)}");
        }
        else
        {
            lines.Add($"    - **Wikidata:** [`{wikidata}`](https://www.wikidata.org/wiki/{wikidata})");
        }
    }

    var hoarePre = GetExt(doc, "hoare_pre");
    if (!string.IsNullOrWhiteSpace(hoarePre))
    {
        lines.Add($"    - **Предусловие `{{P}}`:** {hoarePre}");
    }

    var hoarePost = GetExt(doc, "hoare_post");
    if (!string.IsNullOrWhiteSpace(hoarePost))
    {
        lines.Add($"    - **Постусловие `{{Q}}`:** {hoarePost}");
    }

    lines.Add("");

    var deps = graph.GetDependencies(rel);
    if (deps.Count > 0)
    {
        lines.Add("## Предпосылки (сгенерировано из `depends_on`)");
        lines.Add("");
        foreach (var dep in deps)
        {
            lines.Add($"- [{docs[dep].Frontmatter!.Title}]({RelLink(rel, dep)})");
        }
        lines.Add("");
    }

    lines.Add(StripLeadingH1(bodies[rel]));
    lines.Add("");

    var attachedItems = docs
        .Where(kv => string.Equals(GetExt(kv.Value, "proves"), rel, StringComparison.Ordinal)
                  || string.Equals(GetExt(kv.Value, "states"), rel, StringComparison.Ordinal)
                  || string.Equals(GetExt(kv.Value, "solves"), rel, StringComparison.Ordinal)
                  || string.Equals(GetExt(kv.Value, "verifies"), rel, StringComparison.Ordinal)
                  || string.Equals(GetExt(kv.Value, "plan"), rel, StringComparison.Ordinal))
        .OrderBy(kv => !string.IsNullOrWhiteSpace(GetExt(kv.Value, "states")) ? 0 : (!string.IsNullOrWhiteSpace(GetExt(kv.Value, "verifies")) ? 0 : 1))
        .ThenBy(kv => kv.Key, StringComparer.Ordinal)
        .ToArray();
    if (attachedItems.Length > 0)
    {
        foreach (var (pRel, pDoc) in attachedItems)
        {
            var isState = !string.IsNullOrWhiteSpace(GetExt(pDoc, "states"));
            var isSol = !string.IsNullOrWhiteSpace(GetExt(pDoc, "solves"));
            var isPlan = !string.IsNullOrWhiteSpace(GetExt(pDoc, "verifies"));
            var pk = GetExt(pDoc, "kind") ?? (isState ? "Statement" : (isSol ? "Solution" : (isPlan ? "ExperimentPlan" : "Proof")));
            var headingVerb = isState ? "Постановка" : (isSol ? "Решение" : (isPlan ? "План эксперимента" : "Доказательство"));
            var pTitle = pDoc.Frontmatter?.Title ?? pRel;
            lines.Add($"## {headingVerb} (`{pk}`): [{pTitle}]({RelLink(rel, pRel)})");
            lines.Add("");
            var pFiles = GetExtList(pDoc, "file");
            var pCitation = GetExt(pDoc, "citation");
            var pUrl = GetExt(pDoc, "url");
            var pVerifier = GetExt(pDoc, "prover") ?? GetExt(pDoc, "verifier");
            var pTheorem = GetExt(pDoc, "theorem");
            if (pFiles.Count > 0)
            {
                var firstFile = pFiles[0];
                var verPrefix = !string.IsNullOrWhiteSpace(pVerifier)
                    ? pVerifier
                    : ResolveSourceLabel(firstFile, sourceProfile);
                var thmSuffix = string.IsNullOrWhiteSpace(pTheorem) ? "" : $" · `{pTheorem}`";
                var fileLinks = string.Join(" · ", pFiles.Select(f => $"[`{f}`]({ResolveSourceUrl(f, sourceProfile)})"));
                lines.Add($"*{verPrefix}:* {fileLinks}{thmSuffix}");
                lines.Add("");
            }
            else if (!string.IsNullOrWhiteSpace(pVerifier) || !string.IsNullOrWhiteSpace(pTheorem))
            {
                var metaParts = new List<string>();
                if (!string.IsNullOrWhiteSpace(pVerifier)) metaParts.Add($"*{pVerifier}*");
                if (!string.IsNullOrWhiteSpace(pTheorem)) metaParts.Add($"`{pTheorem}`");
                lines.Add(string.Join(" · ", metaParts));
                lines.Add("");
            }
            if (!string.IsNullOrWhiteSpace(pCitation))
            {
                var urlSuffix = string.IsNullOrWhiteSpace(pUrl) ? "" : $" ([источник]({pUrl}))";
                lines.Add($"*Публикация:* {pCitation}{urlSuffix}");
                lines.Add("");
            }
            else if (!string.IsNullOrWhiteSpace(pUrl))
            {
                lines.Add($"*Ссылка:* [{pUrl}]({pUrl})");
                lines.Add("");
            }
            var pFals = GetExt(pDoc, "falsification");
            if (!string.IsNullOrWhiteSpace(pFals))
            {
                lines.Add($"*Критерий фальсификации:* {pFals}");
                lines.Add("");
            }
            var pPlan = GetExt(pDoc, "plan");
            if (!string.IsNullOrWhiteSpace(pPlan) && docs.TryGetValue(pPlan, out var pPlanDoc))
            {
                lines.Add($"*План эксперимента:* [{pPlanDoc.Frontmatter!.Title}]({RelLink(rel, pPlan)})");
                lines.Add("");
            }
            var pDesign = GetExt(pDoc, "study_design");
            if (!string.IsNullOrWhiteSpace(pDesign))
            {
                lines.Add($"*Дизайн (DoE):* `{pDesign}`");
                lines.Add("");
            }
            var pUncertainty = GetExt(pDoc, "uncertainty");
            if (!string.IsNullOrWhiteSpace(pUncertainty))
            {
                lines.Add($"*Погрешность / мера согласия:* {pUncertainty}");
                lines.Add("");
            }
            var pSeed = GetExt(pDoc, "seed");
            var pParams = GetExt(pDoc, "run_parameters");
            if (!string.IsNullOrWhiteSpace(pSeed) || !string.IsNullOrWhiteSpace(pParams))
            {
                var parts = new List<string>();
                if (!string.IsNullOrWhiteSpace(pSeed)) parts.Add($"сид `{pSeed}`");
                if (!string.IsNullOrWhiteSpace(pParams)) parts.Add($"параметры `{pParams}`");
                lines.Add($"*Параметры:* {string.Join(" · ", parts)}");
                lines.Add("");
            }
            lines.Add(StripLeadingH1(bodies[pRel]));
            lines.Add("");
        }
    }

    if (!string.IsNullOrWhiteSpace(sortMRef) || !string.IsNullOrWhiteSpace(sortTRef))
    {
        lines.Add("## Представления по сортам (сгенерировано из `sort_m` / `sort_t`)");
        lines.Add("");
        if (!string.IsNullOrWhiteSpace(sortMRef) && docs.TryGetValue(sortMRef, out var sM))
        {
            var desc = string.IsNullOrWhiteSpace(sM.Frontmatter?.Description) ? "" : $" — {sM.Frontmatter!.Description}";
            lines.Add($"- **Сорт $\\mathcal{{M}}$:** [{sM.Frontmatter!.Title}]({RelLink(rel, sortMRef)}){desc}");
        }
        if (!string.IsNullOrWhiteSpace(sortTRef) && docs.TryGetValue(sortTRef, out var sT))
        {
            var desc = string.IsNullOrWhiteSpace(sT.Frontmatter?.Description) ? "" : $" — {sT.Frontmatter!.Description}";
            lines.Add($"- **Сорт $\\mathcal{{T}}$:** [{sT.Frontmatter!.Title}]({RelLink(rel, sortTRef)}){desc}");
        }
        lines.Add("");
    }

    var revs = graph.GetDependents(rel);
    if (revs.Count > 0)
    {
        lines.Add("## Следствия (где используется)");
        lines.Add("");
        foreach (var r in revs)
        {
            lines.Add($"- [{docs[r].Frontmatter!.Title}]({RelLink(rel, r)})");
        }
        lines.Add("");
    }

    if (topoIndex is int idx)
    {
        var navParts = new List<string>();
        if (idx > 0)
        {
            var prev = topoClaims[idx - 1];
            navParts.Add($"← [{docs[prev].Frontmatter!.Title}]({RelLink(rel, prev)})");
        }
        if (idx + 1 < topoClaims.Count)
        {
            var next = topoClaims[idx + 1];
            navParts.Add($"[{docs[next].Frontmatter!.Title}]({RelLink(rel, next)}) →");
        }
        if (navParts.Count > 0)
        {
            lines.Add("---");
            lines.Add("");
            lines.Add(string.Join(" | ", navParts));
            lines.Add("");
        }
    }

    var outPath = Path.Combine(outRoot, rel.Replace('/', Path.DirectorySeparatorChar));
    Directory.CreateDirectory(Path.GetDirectoryName(outPath)!);
    File.WriteAllText(outPath, string.Join("\n", lines), new UTF8Encoding(false));
}

static void WritePortalIndex(
    string outRoot,
    string langCode,
    IReadOnlyDictionary<string, ConceptDocument> docs,
    ConceptGraph graph,
    IReadOnlyList<string> topoClaims)
{
    var theory = docs["theories/dqm.md"];
    var lines = langCode == "en"
        ? new List<string>
        {
            "# DQM Research Bundle (OKF / OSN)",
            "",
            "Generated automatically from the single-source OKF bundle in `research/` (`tools/research.csx` + `OpenKnowledgeFormat`). Proofs are currently authored in Russian (`ru-RU`).",
            "",
            "## Unified Theory",
            "",
            $"- **[{theory.Frontmatter!.Title}](theories/dqm.md)** (`sort: {GetExt(theory, "sort")}`)",
            $"  - **Precondition `{{P}}`:** {GetExt(theory, "hoare_pre")}",
            $"  - **Postcondition `{{Q}}`:** {GetExt(theory, "hoare_post")}",
            "",
            "## Topological Claim Chain (`Claim Graph`)",
            "",
            "| # | Domain | Sort | Kind | Claim | Prerequisites (`depends_on`) | Dependents |",
            "| :---: | :--- | :---: | :--- | :--- | :--- | :--- |"
        }
        : new List<string>
        {
            "# Исследовательский граф DQM (OKF / OSN)",
            "",
            "Страницы этого раздела **автоматически сгенерированы** скриптом `tools/research.csx` поверх `OpenKnowledgeFormat` из единого источника — OKF-бандла `research/`.",
            "",
            "## Единая теория",
            "",
            $"- **[{theory.Frontmatter!.Title}](theories/dqm.md)** (`sort: {GetExt(theory, "sort")}`)",
            $"  - **Предусловие `{{P}}`:** {GetExt(theory, "hoare_pre")}",
            $"  - **Постусловие `{{Q}}`:** {GetExt(theory, "hoare_post")}",
            "",
            "## Топологическая цепь утверждений (`Claim Graph`)",
            "",
            "| № | Домен | Сорт | Вид | Утверждение | Предпосылки (`depends_on`) | Следствия |",
            "| :---: | :--- | :---: | :--- | :--- | :--- | :--- |"
        };

    for (var i = 0; i < topoClaims.Count; i++)
    {
        var rel = topoClaims[i];
        var doc = docs[rel];
        var dom = GetExt(doc, "domain") ?? "—";
        var sortVal = GetExt(doc, "sort") ?? "—";
        var kind = GetExt(doc, "osn_kind") ?? doc.Frontmatter!.Type ?? "Claim";

        static string ShortLabel(string p) => Path.GetFileNameWithoutExtension(p).Split('-')[0];
        var depLinks = string.Join(", ", graph.GetDependencies(rel).Select(d => $"[{ShortLabel(d)}]({d})"));
        if (string.IsNullOrEmpty(depLinks)) depLinks = "—";

        var revLinks = string.Join(", ", graph.GetDependents(rel).Where(r => r.StartsWith("claims/", StringComparison.Ordinal)).Select(r => $"[{ShortLabel(r)}]({r})"));
        if (string.IsNullOrEmpty(revLinks)) revLinks = "—";

        lines.Add($"| {i + 1} | `{dom}` | `{sortVal}` | `{kind}` | [{doc.Frontmatter!.Title}]({rel}) | {depLinks} | {revLinks} |");
    }

    var proofFiles = docs.Keys.Where(k => k.StartsWith("proofs/", StringComparison.Ordinal)).OrderBy(k => k, StringComparer.Ordinal).ToArray();
    if (proofFiles.Length > 0)
    {
        lines.Add("");
        lines.Add(langCode == "en" ? "## Proofs (`Proof`)" : "## Доказательства (`Proof`)");
        lines.Add("");
        foreach (var p in proofFiles)
        {
            var doc = docs[p];
            var pk = GetExt(doc, "kind") ?? "Proof";
            lines.Add($"- `{pk}` — [{doc.Frontmatter!.Title}]({p})");
        }
    }

    var entityFiles = docs.Keys.Where(k => k.StartsWith("entities/", StringComparison.Ordinal)).OrderBy(k => k, StringComparer.Ordinal).ToArray();
    if (entityFiles.Length > 0)
    {
        lines.Add("");
        lines.Add(langCode == "en" ? "## Entities (`Entity`)" : "## Сущности (`Entity`)");
        lines.Add("");
        foreach (var e in entityFiles)
        {
            var doc = docs[e];
            var dom = GetExt(doc, "domain") ?? "—";
            var wd = GetExt(doc, "wikidata");
            var wdStr = string.IsNullOrWhiteSpace(wd) ? "" : $" · Wikidata [`{wd}`](https://www.wikidata.org/wiki/{wd})";
            lines.Add($"- `{dom}` — [{doc.Frontmatter!.Title}]({e}){wdStr}");
        }
    }

    var defFiles = docs.Keys.Where(k => k.StartsWith("definitions/", StringComparison.Ordinal)).OrderBy(k => k, StringComparer.Ordinal).ToArray();
    if (defFiles.Length > 0)
    {
        lines.Add("");
        lines.Add(langCode == "en" ? "## Definitions (`Definition`)" : "## Определения (`Definition`)");
        lines.Add("");
        foreach (var d in defFiles)
        {
            var doc = docs[d];
            var dom = GetExt(doc, "domain") ?? "—";
            var wd = GetExt(doc, "wikidata");
            var wdStr = string.IsNullOrWhiteSpace(wd) ? "" : $" · Wikidata [`{wd}`](https://www.wikidata.org/wiki/{wd})";
            lines.Add($"- `{dom}` — [{doc.Frontmatter!.Title}]({d}){wdStr}");
        }
    }

    var opFiles = docs.Keys.Where(k => k.StartsWith("operators/", StringComparison.Ordinal)).OrderBy(k => k, StringComparer.Ordinal).ToArray();
    if (opFiles.Length > 0)
    {
        lines.Add("");
        lines.Add(langCode == "en" ? "## Operators (`Operator`)" : "## Операторы (`Operator`)");
        lines.Add("");
        foreach (var o in opFiles)
        {
            var doc = docs[o];
            var dom = GetExt(doc, "domain") ?? "—";
            var sig = GetExt(doc, "signature");
            var sigStr = string.IsNullOrWhiteSpace(sig) ? "" : $" (`{sig}`)";
            lines.Add($"- `{dom}` — [{doc.Frontmatter!.Title}]({o}){sigStr}");
        }
    }

    var planFiles = docs.Keys.Where(k => k.StartsWith("plans/", StringComparison.Ordinal)).OrderBy(k => k, StringComparer.Ordinal).ToArray();
    if (planFiles.Length > 0)
    {
        lines.Add("");
        lines.Add(langCode == "en" ? "## Experiment Plans (`ExperimentPlan`)" : "## Планы экспериментов (`ExperimentPlan`)");
        lines.Add("");
        foreach (var p in planFiles)
        {
            var doc = docs[p];
            var dom = GetExt(doc, "domain") ?? "general";
            lines.Add($"- `{dom}` — [{doc.Frontmatter!.Title}]({p})");
        }
    }

    var problemFiles = docs.Keys.Where(k => k.StartsWith("problems/", StringComparison.Ordinal)).OrderBy(k => k, StringComparer.Ordinal).ToArray();
    if (problemFiles.Length > 0)
    {
        lines.Add("");
        lines.Add(langCode == "en" ? "## Problems (`Problem`)" : "## Задачи (`Problem`)");
        lines.Add("");
        foreach (var p in problemFiles)
        {
            var doc = docs[p];
            var dom = GetExt(doc, "domain") ?? "general";
            lines.Add($"- `{dom}` — [{doc.Frontmatter!.Title}]({p})");
        }
    }

    var diaryFiles = docs.Keys.Where(k => k.StartsWith("diary/", StringComparison.Ordinal)).OrderBy(k => k, StringComparer.Ordinal).ToArray();
    if (diaryFiles.Length > 0)
    {
        lines.Add("");
        lines.Add(langCode == "en" ? "## Research Diary" : "## Записи исследовательского дневника");
        lines.Add("");
        foreach (var d in diaryFiles)
        {
            lines.Add($"- [{docs[d].Frontmatter!.Title}]({d})");
        }
    }

    var nextFiles = docs.Keys.Where(k => k.StartsWith("next-steps/", StringComparison.Ordinal)).OrderBy(k => k, StringComparer.Ordinal).ToArray();
    if (nextFiles.Length > 0)
    {
        lines.Add("");
        lines.Add(langCode == "en" ? "## Open Hypotheses & Next Steps (`next-steps/`)" : "## Открытые гипотезы и следующие шаги (`next-steps/`)");
        lines.Add("");
        foreach (var n in nextFiles)
        {
            var doc = docs[n];
            var kind = GetExt(doc, "osn_kind") ?? doc.Frontmatter!.Type ?? "Claim";
            lines.Add($"- `{kind}` — [{doc.Frontmatter!.Title}]({n})");
        }
    }

    File.WriteAllText(Path.Combine(outRoot, "index.md"), string.Join("\n", lines) + "\n", new UTF8Encoding(false));
}
