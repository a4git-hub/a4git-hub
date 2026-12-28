"""Draws dark_mode.svg and light_mode.svg. With GH_TOKEN set, also fetches live GitHub stats."""
import json, os, subprocess, tempfile, urllib.request
from html import escape

USER = "a4git-hub"
ART = {
 "dark": [
  "                            fffff",
  "                        fffff:,:fff",
  "                fff   fff,:,:,:,,,fff",
  "            fffff,fffff:,,,,,,,,,,,,fffffff",
  "           fff,,,,,,,,,,:,,,,,,,,,,,,,,,,,fff",
  "         fff,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,ff",
  "         f,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,ff",
  "        ff,,,,,:,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,ff",
  "        f,,,,,,,,,,,,,:;;,,,,,,,,,,,,,,,,,,,,,,f",
  "        f,,,,,,,:,,:,::;,,,,,:,,;,,,,,,,,,,,,,,f",
  "        f,,,,,,,,::;|;:,,,;,::,:,:,,,:,,,,,,,,,ff",
  "        f,,,,,,,::ijj;|;:;:;|i,;,,,,,,,,,,,,,,,ff",
  "        ff,,,,,,,ijtfx|:,:,,,;::,,,,,,,,,,,,,,,f",
  "         f,,,,,,:|xggpmkjxfxfrrrj,,,,,,,,,,,,,ff",
  "         ff,,:,,,,:,;jhmktfftfj|i,,,,,,,,,,,,,f",
  "         ff,:i;,,i,,::irdfr|:fff,,;,,,,,,,,,,,f",
  "         f,,;txrixj|xjrfgfjrffhf,;,jrrj;,,,,,ff",
  "         ff,itkgpqpggxrkmr|jtdggghkhmhr;,,,,,ff",
  "         ff,;tmKKbbqdrrkxj|jkgbbHHbgdfj;,,,;tff",
  "          ff:thqHKKbkijfti;ihpqKKMHpht|:,;j,ff",
  "          ff,jrxppdhj|kgdff|tgqKHMHpx|:,,;,ff",
  "           fff|ijtrtji||ii;itkmdpqmx|:,,|fff",
  "            ff|j|;,:ijfttr|irjjxfdf|i:,fff",
  "             ffi||;,:;i|i;;;:,irffji;,,ff",
  "              ff;|j;;tdmght|;rxtt|i:,,,f",
  "               fff;jtji;i|jrtjj|i:,,,,ff",
  "                ff:i|rxffftr|i;:,,,,;:,f",
  "                 ff,:;;;;ii;;:,,,,:iji,ff",
  "                 ff:,,,,,,,,,,::;ijrr|;,fff",
  "                  f:,itj|||||jjjjrrrtt|;,,ff    x",
  "                  ff,,rxfj|rjrttfxfxxftj;;:fffffffff",
  "                 fxf:::i|jjrtfxkkkhhhkxfftfftxff;||ffff",
  "               hffx,:;;|rtffffxkkkkkkkxxxhhhi;;;i;|i||fffd",
  "              fff;f,;;ii|rrrrrfxxffffkkkkxr;;;;i;;iiii|||fffk",
  "          fffffi|ifff:i||i||jttfftrtfkhxki;;;;ii;;i|||j|i|i|ff",
  "       dfff|i|;;||fhj|:jrrrrrrrfftfxxkdi;;;;;;i;;ii|||jiiiii||",
  "   fffff;||||;;ij|i|ffffxxffffttttxd|;;;i;;;i|;;i;;ijj|iiiii||",
  " fff|;iii|||;;i|||ji;fffrdtddhmji;;;;;;ii;;;;;;i;;|jrj;i||iii|",
  "ffi;j;;i||ji;;||||j|ii;;;;;;i;i;;;;;;;i|;;;;;;;;ii|rri;i||i|ji",
  "j;;i|;i|||j;;i|j||jiiiiiii;;||;;;;;;;;|i;;;;;;;ii|jdj;;||i|||i",
  "|;i|i;i||ji;;i|jjjj|;;i;;i|j|i;;;;;;;||;;;;iiiii|jrtiii|||i|i|",
  "i;i|iii|j|;;;i||jjj|;;i|||iii;;;;;;;||;;;;iiiii|jrdj;ii|ij|i||",
  "i;||;iij|i;;ii|||rji;;i|||iii;;;;;;ij|;;;ii|iii|jrhi;;iij|||||"
 ],
 "light": [
  "                            fffff",
  "                        pqMKddmhmbd",
  "                xdm   kkhmhdhdhmmpKbh",
  "            fmHKqbbppkkdgbqbmqMKmmmddxgppdk",
  "           bqbbKKKHMHK%HdmHbqKKHKqppmgmdpbKbh",
  "         pHbbbKMKKHMHbMKHHbHMKbKHHbqbpbqbbqKKK",
  "         HqpbqHqpbbMHpHMHMM%%KpqqqKHpbbpqbbqKbK",
  "        KqgbqqdhpppHHKpppbMHM%HqpgpbqgbgpqbmqHHK",
  "        HpgpmqmgggbqbpkxxqMbmbHppbgbKmpbpqqgpqH%",
  "        KpbmgbMphdbhmhhkpgpKqhppkbbgbqdqppmgpmbK",
  "        %MbqbKKdmdhxtkhdpmxmddddmhgmghqppppgbggKm",
  "        %MbqbMMpdhfrrktxhkhxtfdkmqmpbqbqqmpK%KqHK",
  "        bpKKKMHmqfr|iithpdggmxhhmqMbHMKpHHKqM%HM",
  "         MHMMqbbdt;,,,,:r;iiij||jmqMHHHHHHgKpKMp",
  "         MMKphpHgdddkj:,;|ii|irtfmdbMMMMM%KbqbM",
  "         pMbhfxdmfmphhfj,ijthmppdmkdpbbgbHKqbpH",
  "         hgbk|ijf;rt;rji,irjfffggxgrjjrkbKMHMHb",
  "         ffKf|;,,,,,,;j;,jtr|,f,,:;:,:jkqHbMqmd",
  "         ffbk|,,,,,,,|j;irtr:,,,,,,,,irxqHqx|fd",
  "          fqk|:,,,,,;fri|fxf:,,,,,,,:|thKxrdfd",
  "          fmgrji,,,:rt;,:iit|,,,,,,,;thppkmhf",
  "           fpktfj|j|rfttffxf|;,,,,,itkgbtkpf",
  "            fptjtkphfri||jtfjrjii:irxhpKMf",
  "             phftrxghkftxkxxhmfjiirfkgqKb",
  "              gdktrxk|:,,:|tx|i||tfkgppH",
  "               hghxr|jfxxtrj|rrtxhdpgmqK",
  "                xphxtjiiii||tfxhgggmkhpM",
  "                 pggdkxkkxxxkhgqpghxrxdqK",
  "                 xdhbgpqbbbqpdkhkfr|jtkdbKh",
  "                  ghpf|jtttttrrrjjj|||txmqqg    f",
  "                  pdmdjiirrjrj||i;ii;i|jxkhdkhffffff",
  "                 ffqhkkfrrrj|i;:;;:::;;ii|ii|;ff,:,ffff",
  "               fffipkxxtj|iiii;:;;;;:;;;;:::,,,,,,:,,,ffff",
  "              fff,imxkfftjjjj|i;iiiii;:;:;i,,,,,,,,,,,,::ffff",
  "          fffff,,,fpfdxttfttr||ii|j|i;:i;,,,,,,,,,,:,,::,,,:ff",
  "       ffff,,,,,::ffrrhr|jjjjj|ii|ii;;,,,,,,,,,,,,,,,:;,,,,,,,",
  "   fffff,:::,,,,::,,ffdfi;iiii||||;,:,,,,,,,,,,,,,,,:;,,,,,,,,",
  " fff:,,,,,:,,,,::::,,fff;,|:,:,:,,,,,,,,,,,,,,,,,,,;i:,,,:,,,:",
  "ff,,:,,,,,:,,,,:,:;,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,:ii,,,:,,,:,",
  ":,,,,,,,:::,,,:::::,,,,,,,,,::,,,,,,,,:,,,,,,,,,,,;,:,,,,,:::,",
  ":,,:,,,:::,,,,::;:;,,,,,,,:::,,,,,,,,::,,,,,,,,,,;i|,,,::,,:,:",
  ",,,:,,,:::,,,,:::;;,,,,,::,,,,,,,,,,::,,,,,,,,,,:i,;,,,:,;,,,:",
  ",,:,,,,::,,,,,,,:;:,,,,,:,,,,,,,,,,,:,,,,,,,,,,:;i:,,,,,;,:::,"
 ]
}

def gql(query, **variables):
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": "bearer " + os.environ["GH_TOKEN"]})
    out = json.load(urllib.request.urlopen(req, timeout=60))
    if "errors" in out:
        raise SystemExit(out["errors"])
    return out["data"]

def fetch_stats():
    u = gql("""query($u:String!){user(login:$u){id followers{totalCount}
      repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){
        nodes{name stargazerCount}}}}""", u=USER)["user"]
    repos = u["repositories"]["nodes"]
    commits = added = deleted = 0
    for repo in repos:
        oids, cursor = set(), None
        while True:
            ref = gql("""query($u:String!,$r:String!,$id:ID!,$c:String){repository(owner:$u,name:$r){
              defaultBranchRef{target{... on Commit{history(first:100,after:$c,author:{id:$id}){
              pageInfo{hasNextPage endCursor} nodes{oid}}}}}}}""",
              u=USER, r=repo["name"], id=u["id"], c=cursor)["repository"]["defaultBranchRef"]
            if not ref:
                break
            h = ref["target"]["history"]
            oids.update(n["oid"] for n in h["nodes"])
            if not h["pageInfo"]["hasNextPage"]:
                break
            cursor = h["pageInfo"]["endCursor"]
        commits += len(oids)
        if repo["name"] == USER or not oids:
            continue
        # Count lines from a clone so lock files don't inflate the total
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(["git", "clone", "-q", "--bare", f"https://github.com/{USER}/{repo['name']}.git", d], check=True)
            log = subprocess.run(["git", "-C", d, "log", "--numstat", "--format=@%H", "--", ".",
                ":(exclude,glob)**/package-lock.json", ":(exclude,glob)**/Podfile.lock",
                ":(exclude,glob)**/yarn.lock"], capture_output=True, text=True, errors="replace", check=True).stdout
        mine = False
        for line in log.splitlines():
            if line.startswith("@"):
                mine = line[1:] in oids
            elif mine and line:
                a, b, _ = line.split("\t", 2)
                if a != "-":
                    added += int(a)
                    deleted += int(b)
    return {"repos": len(repos), "stars": sum(r["stargazerCount"] for r in repos),
            "followers": u["followers"]["totalCount"], "commits": commits,
            "added": added, "deleted": deleted}

WIDTH = 60  # characters in the info column

def row(key, value):
    dots = "." * max(2, WIDTH - len(key) - len(value) - 5)
    return [(". ", "d"), (key, "k"), (": " + dots + " ", "d"), (value, "v")]

def head(title):
    return [(title + " " + "-" * (WIDTH - len(title) - 1), "t")]

def pair(k1, v1, k2, v2):
    left = WIDTH // 2 + 4
    a = [(". ", "d"), (k1, "k"), (": " + "." * max(2, left - len(k1) - len(v1) - 5) + " ", "d"), (v1, "v")]
    right = WIDTH - left - 3
    return a + [(" | ", "t"), (k2, "k"), (": " + "." * max(2, right - len(k2) - len(v2) - 3) + " ", "d"), (v2, "v")]

def lines(s):
    n = lambda k: f"{s[k]:,}" if k in s else "--"
    loc = f"{s['added'] - s['deleted']:,}" if "added" in s else "--"
    return [
        head("aditya@singh"),
        row("OS", "macOS"),
        row("Uptime", "16 years"),
        row("Host", "Lumina Grades"),
        row("Kernel", "Lead Developer"),
        row("IDE", "VS Code, Xcode, Antigravity"),
        row("AI.Tools", "Claude Code"),
        [],
        row("Languages.Programming", "Python, Swift, TS, C++, Java"),
        row("Languages.Computer", "HTML, CSS, JSON"),
        row("Languages.Real", "English, Spanish, Hindi"),
        [],
        row("Hobbies.Software", "iOS and web apps"),
        row("Hobbies.Hardware", "ESP32, embedded sensors"),
        row("Hobbies.Other", "Piano, Soccer, Videogames"),
        [],
        head("- Contact"),
        row("Email", "aditya3mail@gmail.com"),
        row("LinkedIn", "a4Linked-In"),
        row("Discord", "a4disc"),
        [],
        head("- GitHub Stats"),
        pair("Repos", n("repos"), "Stars", n("stars")),
        pair("Commits", n("commits"), "Followers", n("followers")),
        [(". ", "d"), ("Lines of Code on GitHub", "k"), (": ", "d"), (loc, "v"), (" ( ", "d"),
         (n("added") + "++", "g"), (", ", "d"), (n("deleted") + "--", "r"), (" )", "d")],
    ]

THEMES = {
    "dark": dict(bg="#161b22", t="#c9d1d9", d="#616e7f", k="#ffa657", v="#a5d6ff", g="#3fb950", r="#f85149"),
    "light": dict(bg="#f6f8fa", t="#24292f", d="#8c959f", k="#953800", v="#0a3069", g="#1a7f37", r="#cf222e"),
}

def text(x, y, spans, c, size):
    # textLength keeps columns aligned whatever monospace font the viewer has
    total = sum(len(s) for s, _ in spans)
    body = "".join(f'<tspan fill="{c[k]}">{escape(s)}</tspan>' for s, k in spans)
    return (f'<text x="{x}" y="{y}" font-size="{size}" textLength="{total * size * 0.6:.1f}" '
            f'xml:space="preserve">{body}</text>')

def draw(stats):
    for mode, c in THEMES.items():
        info, art = lines(stats), ART[mode]
        height = max(len(info) * 20, len(art) * 11.5) + 40
        top = (height - len(art) * 11.5) // 2
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="985" height="{height}" viewBox="0 0 985 {height}" '
               'font-family="Consolas, Menlo, DejaVu Sans Mono, monospace">',
               f'<rect width="985" height="{height}" rx="14" fill="{c["bg"]}"/>']
        out += [text(20, top + 9 + i * 11.5, [(a, "t")], c, 10) for i, a in enumerate(art) if a]
        out += [text(408, 36 + i * 20, l, c, 15.5) for i, l in enumerate(info) if l]
        with open(f"{mode}_mode.svg", "w") as f:
            f.write("\n".join(out + ["</svg>"]))

if __name__ == "__main__":
    draw(fetch_stats() if os.environ.get("GH_TOKEN") else {})
