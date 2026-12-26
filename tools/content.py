"""Everything the site says, in English and Japanese. tools/build.py turns this into the HTML pages.

A value is either a plain string (the same in both languages) or L(en, ja). Strings may hold a little inline HTML
(<b>, <a>, <code>). Every number here comes from the project's own README or results files; the README links are
next to them so they can be checked.
"""


def L(en, ja):
    return {"en": en, "ja": ja}


GITHUB = "https://github.com/Arnav-Sinha01"
SITE = "https://arnav-sinha01.github.io/arnav-portfolio"
EMAIL = "sinhaarnav716@gmail.com"
PHONE = "+91 92050 75804"
LINKEDIN = "https://www.linkedin.com/in/arnav-sinha01"
ATCODER = "https://atcoder.jp/users/Ardeku01"
LEETCODE = "https://leetcode.com/u/Ardeku"

# Shown in the footer and the sitemap.
UPDATED = "2026-12-27"

# Flip once arnav-sinha01.github.io/docflow/ (the recorded review session) is live.
DOCFLOW_LIVE = True

# Test counts per repo, as the READMEs and CI report them. The home page adds them up.
TESTS = {"docflow": 111, "sba": 20, "runescan": 57, "jlpt": 153, "memoforge": 81, "rti": 34}

NAME = L("Arnav Sinha", "アルナブ・シンハ")

META = {
    "title": L("Arnav Sinha · AI/ML engineer", "アルナブ・シンハ · AI/MLエンジニア"),
    "description": L(
        "Arnav Sinha, AI/ML engineer graduating in 2027. Document AI, fine-tuned local LLMs, credit-risk modelling and "
        "RPA, each with held-out tests, CI and live demos.",
        "2027年卒業予定のAI/MLエンジニア、アルナブ・シンハのポートフォリオ。文書AI、ローカルLLMのファインチューニング、"
        "信用リスクモデル、RPA。どれもテスト、CI、デモ付きです。",
    ),
}

UI = {
    "skip": L("Skip to content", "本文へ移動"),
    "nav_work": L("Projects", "プロジェクト"),
    "nav_game": L("Games", "ゲーム"),
    "nav_about": L("About me", "自己紹介"),
    "nav_experience": L("Experience", "経歴"),
    "nav_contact": L("Contact", "連絡先"),
    "lang_switch": L("日本語", "English"),
    "lang_switch_label": L("このページを日本語で読む", "Read this page in English"),
    "theme": L("Switch between light and dark", "ライト/ダークを切り替え"),
    "menu": L("Menu", "メニュー"),
    "cv": L("CV", "英文CV"),
    "cv_title": L("Download a CV (PDF, one page)", "英文CVをダウンロード（PDF・1ページ）"),
    "cv_note": L("Same facts in each; the order changes with the role.", "内容は同じで、職種に合わせて順番を変えています。"),
    "cv_text": L("Plain-text CV", "英文CV（テキスト版）"),
    "live": L("Try it live", "デモを試す"),
    "replay": L("Open the review screen", "レビュー画面を開く"),
    "code": L("Code", "コード"),
    "case": L("Case study", "詳しく見る"),
    "all_work": L("All work", "プロジェクト一覧"),
    "next": L("Next project", "次のプロジェクト"),
    "evidence": L("Source", "出典"),
    "table": L("Show the numbers as a table", "表で見る"),
    "copy": L("Copy", "コピー"),
    "copied": L("Copied", "コピーしました"),
    "updated": L("Updated", "更新"),
    "private": L("Code is private", "コードは非公開"),
    "verify": L("Verify", "確認する"),
    "view": L("View certificate", "証明書を見る"),
}

HERO = {
    "eyebrow": L("AI/ML engineer · B.Tech CSE, graduating 2027", "AI/MLエンジニア · 2027年卒業予定（B.Tech CSE）"),
    "lede": L(
        "I build document AI and local LLM systems, and the tests that show whether they work.",
        "文書AIとローカルLLMのシステムを作り、本当に機能するかを確かめるテストまで用意します。",
    ),
    "sub": L(
        "Final-year Computer Science student at Lovely Professional University. Each project below runs its tests in CI "
        "and says what it can't do yet, and the machine-learning ones say how the model was chosen and what it was "
        "tested on. Open to full-time and freelance AI/ML and software work, remote or in Japan, and happy to talk "
        "with teams anywhere.",
        "ラヴリー・プロフェッショナル大学（インド）コンピューターサイエンス学科の最終学年です。下のプロジェクトはどれもCIでテストを"
        "実行し、まだできないことも書いています。機械学習のものは、モデルの選び方と評価に使ったデータも明記しています。正社員・"
        "フリーランスのどちらでも、リモートまたは日本でのお仕事を希望しています。どの国のチームからのご連絡も歓迎します。",
    ),
    "facts": [
        (L("Based in", "所在地"), L("Ghaziabad, India", "インド・ガーズィヤーバード")),
        (L("Languages", "言語"), L("English (C2), Hindi, Japanese (JLPT N3 taken Dec 2026, result pending)",
                                   "英語（C2）、ヒンディー語、日本語（2026年12月にJLPT N3受験、結果待ち）")),
        (L("Focus", "専門"), L("Document AI · LLM evaluation · applied ML · automation",
                               "文書AI · LLMの評価 · 機械学習の応用 · 自動化")),
    ],
}

# The four numbers under the hero. Each links to the README section that reports it.
PROOF = [
    {
        "value": "85%",
        "label": L("of receipt totals read correctly from phone photos by a fine-tuned 0.5B model. A model six times "
                   "its size gets 67%.",
                   "スマホで撮ったレシートの合計金額を、ファインチューニングした0.5Bモデルが85%正しく読み取りました。6倍の"
                   "大きさのモデルは67%です。"),
        "project": "docflow",
        "href": f"{GITHUB}/docflow#results",
    },
    {
        "value": "33%",
        "label": L("of loan charge-offs fall in the tenth of loans the model rates riskiest, on 2022–23 loans it never "
                   "saw. Picking at random finds 10%.",
                   "学習に使っていない2022〜23年の融資で、モデルが最もリスクが高いとした上位10%に貸し倒れの33%が"
                   "入りました。無作為なら10%です。"),
        "project": "sba",
        "href": f"{GITHUB}/sba-loan-risk#results",
    },
    {
        "value": "93.5%",
        "label": L("of translations pass every check with a 2B vision model on a 4 GB GPU, against 71% for a 3B model, "
                   "at twice the speed.",
                   "4GBのGPUで動く2Bの視覚言語モデル（VLM）で、翻訳の93.5%がすべてのチェックを通過しました。3Bモデルは71%で、"
                   "速度は2倍です。"),
        "project": "runescan",
        "href": f"{GITHUB}/runescan#choosing-the-model",
    },
    {
        "value": "71.7%",
        "label": L("accuracy on hand-written Bengali applications for a router trained only on English. TF-IDF gets "
                   "5%, which is chance.",
                   "英語だけで学習した振り分けモデルが、手書きのベンガル語の申請で71.7%の正解率を出しました。TF-IDFは"
                   "偶然と同じ5%です。"),
        "project": "rti",
        "href": f"{GITHUB}/Prompt-Based-Classification-of-RTI-Applications-in-Bengali-Language#results",
    },
]

SECTIONS = {
    "work": (L("Selected work", "主なプロジェクト"),
             L("{work_lede}", "{work_lede}")),
    "more": (L("Also", "その他"), None),
    "experience": (L("Experience", "経歴"), None),
    "skills": (L("Skills, and where I used them", "スキルと使用したプロジェクト"),
               L("A dot means the skill is used in that project's code, so you can check it there.",
                 "点は、そのプロジェクトのコードで使っていることを示します。実際のコードで確認できます。")),
    "credentials": (L("Certifications and achievements", "資格・実績"), None),
    "education": (L("Education", "学歴"), None),
    "contact": (L("Let's talk", "お気軽にご連絡ください"),
                L("Have a role, a project, or a pile of receipts? Email is the quickest way to reach me.",
                  "募集中のポジションでも、お仕事のご依頼でも、山積みのレシートでも。メールが一番早く届きます。")),
}

EXPERIENCE = [
    {
        "org": "Persistent Systems",
        "role": L("AI/ML Mentee, Industry Mentorship Program", "AI/MLメンティー（産業メンターシッププログラム）"),
        "when": L("Mar – Jul 2026 · Remote", "2026年3月〜7月 · リモート"),
        "points": [
            L("Built <a href=\"work/runescan/\">RuneScan</a>, an offline screen translator for Japanese, Korean and "
              "Chinese comics and novels that runs a 4-bit vision-language model inside 4 GB of VRAM.",
              "日中韓の漫画・小説をオフラインで翻訳する<a href=\"work/runescan/\">RuneScan</a>を開発。4ビット量子化した画像言語"
              "モデルを4GBのVRAMで動かします。"),
            L("Added a VRAM pre-flight check that refuses a model with an itemised estimate instead of crashing "
              "halfway through loading.",
              "モデルの読み込み途中でクラッシュする代わりに、内訳付きの見積もりを示して拒否するVRAM事前チェックを追加。"),
            L("Chose the model with a three-layer eval: Qwen3-VL-2B passed 93.5% of checks against 71% for "
              "Qwen2.5-VL-3B, at twice the speed. Shipped as a FastAPI service with Docker and 57 tests in CI.",
              "3層の評価でモデルを選定。Qwen3-VL-2Bはチェック通過率93.5%（Qwen2.5-VL-3Bは71%）で、速度は2倍。FastAPI"
              "サービスとして、DockerとCIの57件のテストを付けて公開。"),
        ],
    },
    {
        "org": "S.R. Academy",
        "role": L("Machine Learning Intern", "機械学習インターン"),
        "when": L("Aug 2025", "2025年8月"),
        "points": [
            L("Built a question-prediction and student-performance model with Python and scikit-learn on 500+ "
              "records, with about 85% prediction accuracy.",
              "Pythonとscikit-learnで、500件以上の記録から出題予測と成績分析のモデルを作成。予測精度は約85%。"),
        ],
    },
    {
        "org": "Medelan Life Sciences Pvt. Ltd.",
        "role": L("Web Development Intern", "Web開発インターン"),
        "when": L("Jun – Jul 2025", "2025年6月〜7月"),
        "points": [
            L("Worked with the development team to rebuild 10+ pages of the company website with responsive HTML and "
              "CSS.",
              "開発チームと協力し、会社のWebサイトの10ページ以上をレスポンシブなHTMLとCSSで作り直しました。"),
        ],
    },
]

# Columns of the skills table, in order.
SKILL_PROJECTS = ["docflow", "sba", "runescan", "jlpt", "memoforge", "rti"]
SKILLS = [
    (L("Python", "Python"), "docflow sba runescan memoforge rti"),
    (L("SQL (PostgreSQL, DuckDB)", "SQL（PostgreSQL・DuckDB）"), "docflow sba"),
    (L("TypeScript, React", "TypeScript・React"), "jlpt"),
    (L("JavaScript in the browser", "ブラウザのJavaScript"), "docflow sba jlpt"),
    (L("FastAPI services", "FastAPIサービス"), "docflow sba runescan memoforge rti"),
    (L("Docker", "Docker"), "docflow runescan memoforge rti"),
    (L("CI with GitHub Actions", "GitHub ActionsのCI"), "docflow sba runescan jlpt memoforge rti"),
    (L("LoRA fine-tuning", "LoRAによるファインチューニング"), "docflow"),
    (L("Local LLMs (Ollama, LM Studio, GGUF)", "ローカルLLM（Ollama・LM Studio・GGUF）"), "docflow runescan memoforge"),
    (L("OCR and vision-language models", "OCR・視覚言語モデル（VLM）"), "docflow runescan memoforge"),
    (L("LLM evaluation, LLM-as-judge", "LLMの評価・LLM-as-judge"), "docflow runescan memoforge"),
    (L("RAG and retrieval (BM25, embeddings)", "RAG・検索（BM25・埋め込み）"), "memoforge"),
    (L("Embeddings and multilingual NLP", "埋め込み・多言語NLP"), "memoforge rti"),
    (L("scikit-learn, LightGBM", "scikit-learn・LightGBM"), "sba rti"),
    (L("Calibration, held-out tests, bootstrap intervals", "確率の較正・ホールドアウト評価・ブートストラップ区間"), "docflow sba rti"),
    (L("Agents, tool calling, MCP", "エージェント・ツール呼び出し・MCP"), "docflow"),
    (L("RPA and workflow automation (Playwright, n8n)", "RPA・ワークフロー自動化（Playwright・n8n）"), "docflow"),
    (L("Offline web apps (PWA, IndexedDB)", "オフラインWebアプリ（PWA・IndexedDB）"), "jlpt"),
]
SKILLS_ALSO = L(
    "Also: Automation Anywhere A360 (certified), UiPath Studio, Blue Prism, C#, Unity, C++, Java, Streamlit, PyQt6, "
    "LangSmith, Git.",
    "その他：Automation Anywhere A360（認定）、UiPath Studio、Blue Prism、C#、Unity、C++、Java、Streamlit、PyQt6、"
    "LangSmith、Git。",
)

CERTS = [
    {
        "name": L("Certified Essentials Automation Professional (A360)", "Certified Essentials Automation Professional（A360）"),
        "issuer": "Automation Anywhere",
        "when": L("Dec 2025 · valid to Dec 2027", "2025年12月 · 2027年12月まで有効"),
        "note": "ID AAESSE2024A360-168043849",
        "img": "cert-automation-anywhere",
    },
    {
        "name": L("Cloud Computing, Elite", "Cloud Computing（Elite）"),
        "issuer": L("NPTEL, IIT Kharagpur", "NPTEL（インド工科大学カラグプル校）"),
        "when": L("Jan – Apr 2025 · 12-week course", "2025年1月〜4月 · 12週間"),
        "img": "cert-nptel-cloud",
    },
    {
        "name": L("EF SET English Certificate, C2 Proficient (74/100)", "EF SET 英語証明書 C2 Proficient（74/100）"),
        "issuer": "EF SET",
        "when": L("Nov 2024", "2024年11月"),
        "img": "cert-efset",
    },
    {
        "name": L("Responsive Web Design", "Responsive Web Design"),
        "issuer": "freeCodeCamp",
        "when": L("Dec 2023 · about 300 hours", "2023年12月 · 約300時間"),
        "href": "https://freecodecamp.org/certification/fcceb50b1c6-07ad-460b-a158-37c55d6cf4cd/responsive-web-design",
        "img": "cert-freecodecamp",
    },
    {
        "name": L("Blender Environment Artist: Create 3D Worlds", "Blender Environment Artist: Create 3D Worlds"),
        "issuer": "Udemy",
        "when": L("Nov 2023 · 12 hours", "2023年11月 · 12時間"),
        "href": "https://ude.my/UC-c5a16f47-5c4e-4a5c-b030-3aaf15160e02",
        "img": "cert-udemy-blender",
    },
]
CERTS_MORE = [
    L("NASSCOM: Generative AI <span>Mar 2026</span>", "NASSCOM：Generative AI <span>2026年3月</span>"),
    L("Infosys Springboard: Prompt Engineering; Master Generative AI &amp; Tools; Build GenAI Apps with No-Code Tools "
      "<span>Aug 2025</span>",
      "Infosys Springboard：Prompt Engineering、Master Generative AI &amp; Tools、Build GenAI Apps with No-Code Tools "
      "<span>2025年8月</span>"),
    L("IBM: Hardware and Operating Systems, with honors <span>Oct 2024</span>",
      "IBM：Hardware and Operating Systems（優秀修了） <span>2024年10月</span>"),
    L("Google: The Bits and Bytes of Computer Networking <span>Sep 2024</span>",
      "Google：The Bits and Bytes of Computer Networking <span>2024年9月</span>"),
]
ACHIEVEMENTS = [
    {"value": "1167", "label": L("AtCoder rating, 5 Kyu, top 9.4%", "AtCoderレーティング（5級、上位9.4%）"), "href": ATCODER},
    {"value": "116", "label": L("LeetCode problems solved, 38 Medium and 16 Hard", "LeetCodeで解いた問題数（Medium 38・Hard 16）"), "href": LEETCODE},
    {"value": "5★", "label": L("HackerRank in Python and C++, 3★ in Java", "HackerRank：PythonとC++で5つ星、Javaで3つ星")},
    {"value": "CTF", "label": L("Encrypt Edge national CTF hackathon, GeeksforGeeks at LPU, Nov 2024",
                                "全国CTFハッカソン「Encrypt Edge」に参加（GeeksforGeeks・LPU、2024年11月）")},
]

EDUCATION = [
    {
        "school": L("Lovely Professional University, Phagwara", "ラヴリー・プロフェッショナル大学（パグワラ）"),
        "what": L("B.Tech, Computer Science and Engineering · CGPA 7.17", "B.Tech コンピューターサイエンス・エンジニアリング · CGPA 7.17"),
        "when": L("2023 – 2027 (expected)", "2023年〜2027年（卒業予定）"),
        "note": L("Coursework: machine learning, deep learning, NLP, computer vision, robotic process automation, data "
                  "structures and algorithms, operating systems, databases, computer networks.",
                  "履修科目：機械学習、深層学習、自然言語処理、コンピュータビジョン、RPA、データ構造とアルゴリズム、OS、"
                  "データベース、コンピュータネットワーク。"),
    },
    {
        "school": L("Bharat Mata Saraswati Bal Mandir, Narela, Delhi", "Bharat Mata Saraswati Bal Mandir（デリー・ナレラ）"),
        "what": L("Class XII", "第12学年（高校卒業）"),
        "when": L("2023", "2023年"),
    },
    {
        "school": L("St. Thomas School, Indirapuram, Ghaziabad", "St. Thomas School（ガーズィヤーバード）"),
        "what": L("Class X (CBSE) · 89.8%", "第10学年（CBSE） · 89.8%"),
        "when": L("2021", "2021年"),
    },
]

CVS = [
    {"file": "Arnav_Sinha_CV_2027.pdf", "name": L("AI/ML and LLM engineering", "AI/ML・LLMエンジニア向け"),
     "note": L("The default: document AI and LLM projects first", "標準版：文書AIとLLMのプロジェクトを先頭に")},
    {"file": "Arnav_Sinha_CV_2027_Agentic_AI_Automation.pdf", "name": L("Agentic AI and automation", "AIエージェント・自動化向け"),
     "note": L("Agents, MCP, RPA and n8n first", "エージェント、MCP、RPA、n8nを先頭に")},
    {"file": "Arnav_Sinha_CV_2027_Applied_ML_Data.pdf", "name": L("Applied ML and data", "機械学習・データ向け"),
     "note": L("The credit-risk model and evaluation method first", "信用リスクモデルと評価方法を先頭に")},
]

MORE_WORK = [
    {
        "name": "Real-Time Process Monitoring Dashboard",
        "what": L("A desktop app with live CPU, memory and disk charts and a process manager to search, filter and end "
                  "tasks. Team project for the operating systems course, Mar–Apr 2025. Python, PyQt6, psutil.",
                  "CPU・メモリ・ディスクの使用量をリアルタイムでグラフ表示し、プロセスの検索・絞り込み・終了ができるデスクトップ"
                  "アプリ。OSの授業のチームプロジェクト（2025年3〜4月）。Python、PyQt6、psutil。"),
        "href": f"{GITHUB}/Real-Time-Process-Monitoring-Dashboard",
    },
    {
        "name": "LoreKeeper",
        "what": L("An offline chat engine grounded in a 9.8k-article knowledge base with BM25 search and layered memory. "
                  "A 70-question quiz with false-premise traps and a 32-turn drift test; looping replies fell from 23 of "
                  "32 to 9. Python (asyncio), SQLite FTS5, Ollama, a PWA over Tailscale.",
                  "9,800件の記事をBM25で検索し、それに基づいて答えるオフラインのチャットエンジン。誤った前提を含む70問のクイズと"
                  "32ターンの会話テストで評価し、同じ返答の繰り返しを32回中23回から9回に減らしました。Python（asyncio）、"
                  "SQLite FTS5、Ollama、Tailscale経由のPWA。"),
    },
]

# ---------------------------------------------------------------------------------------------------------------
# Projects. "chart" rows are (label, value, note for the tooltip); "hi" marks the highlighted bar.

PROJECTS = [
    {
        "slug": "docflow",
        "name": "DocFlow",
        "kicker": L("Document AI · fine-tuning · agents · RPA", "文書AI · ファインチューニング · エージェント · RPA"),
        "year": "2026",
        "tagline": L("Receipts and invoices in, checked records out. A person only looks at the ones that don't add up.",
                     "レシートや請求書を読み取り、検証済みのデータにします。計算が合わないものだけを人が確認します。"),
        "summary": L("Reads receipts and invoices with OCR, extracts the fields with rules and calls a local model only "
                     "when they fail. Every result is checked against its own arithmetic before it is approved, and the "
                     "rest go to a review screen.",
                     "OCRでレシートや請求書を読み、まずルールで項目を抽出し、失敗したときだけローカルLLMを使います。結果はすべて"
                     "金額の計算で検証してから承認し、合わないものはレビュー画面に回します。"),
        "stack": ["Python", "FastAPI", "PostgreSQL", "RapidOCR", "Ollama", "LoRA (PEFT)", "MCP", "Playwright", "n8n", "Docker"],
        "code": f"{GITHUB}/docflow",
        "demo": "https://arnav-sinha01.github.io/docflow/",
        "writeup": (f"{GITHUB}/docflow/tree/main/finetune", L("Fine-tuning write-up", "ファインチューニングの詳細")),
        "media": {"img": "docflow-review", "alt": L("DocFlow's review screen: a receipt photo next to the extracted fields and the checks",
                                                     "DocFlowのレビュー画面：レシートの写真と抽出した項目、検証結果")},
        "stats": [
            ("85%", L("of totals right from phone photos, fine-tuned Qwen2.5-0.5B", "スマホ写真からの合計金額の正解率（ファインチューニングしたQwen2.5-0.5B）")),
            ("67%", L("for Qwen2.5-3B, a model six times the size", "6倍の大きさのQwen2.5-3Bの場合")),
            ("0.7 s", L("per receipt, against 8.2 s for the 3B", "1枚あたりの処理時間（3Bは8.2秒）")),
            ("{tests}", L("automated tests, 95% line coverage", "件の自動テスト（行カバレッジ95%）")),
        ],
        "problem": [
            L("Teams that handle expenses still type receipt totals in by hand, or trust OCR that reads a 9 as an 8. "
              "Extraction is easy to demo and hard to trust: a wrong total that is approved without anyone looking "
              "costs more than one a person has to fix. I wanted a pipeline that knows when it isn't sure.",
              "経費を扱う現場では、今もレシートの合計を手で入力したり、9を8と読み違えるOCRをそのまま信じたりしています。抽出の"
              "デモは簡単でも、信頼できるものにするのは難しい。誰も見ないまま承認された誤った合計は、人が直す1件よりも高くつきます。"
              "自分が確信を持てないときに、それが分かるパイプラインを作りたいと考えました。"),
        ],
        "built": [
            (L("Reading", "読み取り"),
             L("PDFs use their text layer. Scans and phone photos go through RapidOCR, and the words are grouped back "
               "into rows.",
               "PDFはテキスト層を使います。スキャンや写真はRapidOCRで読み、単語を行ごとにまとめ直します。")),
            (L("Cheapest first", "安い方法から順に"),
             L("Regex rules run first. Only when their result doesn't reconcile does a local model run, returning JSON "
               "in a fixed schema through Ollama.",
               "まず正規表現のルールで抽出し、結果が合わないときだけローカルモデルを呼びます。モデルはOllama経由で決まった"
               "スキーマのJSONを返します。")),
            (L("Checks", "検証"),
             L("Items, tax and discounts must add up to the total, and the total must appear in the text. A receipt that "
               "passes is approved; one that fails goes to the review queue with the reason.",
               "品目・税・割引の合計が総額と一致し、総額が本文に印字されていること。通ればそのまま承認、通らなければ理由と"
               "一緒にレビュー待ちに回します。")),
            (L("Review", "レビュー"),
             L("A web screen shows the original next to the fields, with approve, correct and reject. Every action is "
               "kept in an audit trail.",
               "Web画面で原本と抽出結果を並べて表示し、承認・修正・却下ができます。操作はすべて監査ログに残ります。")),
            (L("Around it", "周辺の仕組み"),
             L("A FastAPI service on PostgreSQL, an MCP server and a tool-calling agent over the same operations, a "
               "Playwright bot that collects invoices from a supplier portal, and an n8n workflow that checks signed "
               "webhooks and alerts reviewers on Slack.",
               "PostgreSQL上のFastAPIサービス、同じ操作を使うMCPサーバーとツール呼び出しエージェント、取引先ポータルから請求書"
               "を集めるPlaywrightのボット、署名付きWebhookを検証してSlackで知らせるn8nのワークフロー。")),
        ],
        "checked": [
            L("CORD v2: 100 real receipts from Indonesian shops and restaurants, with labelled totals and items. All rule, "
              "prompt and training work used the train and validation splits. Before training, 109 training receipts "
              "that were near-copies of validation or test receipts were dropped, leaving 691.",
              "データはCORD v2（インドネシアの店舗・飲食店の実際のレシート100枚、合計と品目のラベル付き）。ルール、プロンプト、"
              "学習の調整はすべて学習用と検証用のデータで行いました。学習前に、検証用・テスト用とほぼ同じ学習用レシート109枚を"
              "除き、691枚で学習しています。"),
            L("The model and the default setting were chosen on validation by rules written down before the test. The "
              "fine-tuned model was scored on the test receipts once, and differences come with 95% bootstrap intervals.",
              "モデルと標準設定は、テスト前に書き残したルールに従って検証データで選びました。ファインチューニング後のモデルの"
              "テスト評価は1回のみで、差には95%のブートストラップ区間を付けています。"),
        ],
        "chart": {
            "title": L("Receipt totals read correctly from 100 test photos", "テスト写真100枚で合計金額を正しく読めた割合"),
            "unit": "%", "max": 100, "ref": (95, L("95% is the most possible: five receipts have no labelled total",
                                                    "5枚は合計のラベルがないため、最大は95%")),
            "rows": [
                (L("Regex rules only", "ルールのみ"), 66, L("Under 1 ms per receipt", "1枚1ミリ秒未満")),
                (L("Qwen2.5-3B only", "Qwen2.5-3Bのみ"), 67, L("8.2 s per receipt (median)", "1枚8.2秒（中央値）")),
                (L("Rules, then the 3B (default)", "ルール→3B（標準）"), 74, L("5.5 s median, 55% auto-approved", "中央値5.5秒、55%を自動承認")),
                (L("Rules, fine-tuned 0.5B, then the 3B", "ルール→0.5B→3B"), 82, L("72% auto-approved", "72%を自動承認")),
                (L("Fine-tuned Qwen2.5-0.5B only", "ファインチューニングした0.5Bのみ"), 85, L("0.7 s median, 0.8 GB of GPU memory", "中央値0.7秒、GPUメモリ0.8GB")),
            ],
            "hi": 4,
        },
        "results": [
            L("The 3B above uses its own longer prompt. Given the fine-tuned model's short prompt and schema it gets 61%, "
              "24 points behind (95% interval +15 to +33). On the dataset's own clean text it gets 95%, so most of what is "
              "left comes from OCR.",
              "上の3Bは専用の長いプロンプトを使っています。ファインチューニングしたモデルと同じ短いプロンプトとスキーマでは61%で、"
              "差は24ポイントです（95%区間+15〜+33）。データセット付属のきれいなテキストでは95%なので、残りの誤りのほとんどはOCRによるものです。"),
            L("Putting it into the cascade auto-approved 17 more receipts but also one more with a wrong total. I had "
              "decided before the test that the default only changes if that count doesn't go up, so the default stayed "
              "as it was and the fine-tuned cascade is a setting.",
              "カスケードに組み込むと自動承認が17件増えましたが、合計が誤ったまま承認されたものも1件増えました。テスト前に"
              "「この件数が増えない場合だけ標準設定を変える」と決めていたため、標準は変えず、設定で選べるようにしました。"),
        ],
        "limits": [
            L("Most errors on photos come from OCR, which merges neighbouring rows and glues tokens together. A "
              "layout-aware OCR, or a vision model reading the photo directly, is what I'd try next.",
              "写真での誤りの多くはOCRが原因です（隣の行の結合、単語のくっつき）。次はレイアウトを理解するOCRや、写真を直接読む"
              "視覚言語モデルを試します。"),
            L("Tested only on Indonesian shop and restaurant receipts. Multi-page invoices and handwriting would need "
              "layout-aware models.",
              "テストはインドネシアの店舗・飲食店のレシートのみです。複数ページの請求書や手書きにはレイアウトを扱えるモデルが"
              "必要です。"),
            L("Tables are created directly by the ORM. A real deployment would need migrations.",
              "テーブルはORMで直接作成しています。本番運用にはマイグレーションが必要です。"),
        ],
    },
    {
        "slug": "sba",
        "name": "SBA Loan Risk",
        "kicker": L("Tabular ML · credit risk · calibration", "表形式データの機械学習 · 信用リスク · 確率の較正"),
        "year": "2026",
        "tagline": L("Will a small-business loan be charged off within three years? Predicted from what the lender knows on "
                     "approval day, and tested on years the model never saw.",
                     "中小企業向け融資が3年以内に貸し倒れになるか。承認日に分かる情報だけで予測し、学習に使っていない年で"
                     "テストしました。"),
        "summary": L("A credit-risk model on 639,000 public US Small Business Administration loans, trained on 2010–16 "
                     "and tested once on 2022–23 after a leak audit. It scores applications with a probability, a risk "
                     "tenth and its top three reasons, in an API and in the browser.",
                     "米国中小企業庁（SBA）の公開融資データ約63.9万件を使った信用リスクモデル。2010〜16年で学習し、リーク監査の"
                     "あと2022〜23年で1回だけテストしました。申請ごとに確率、リスクの十分位、上位3つの理由を返し、APIとブラウザで"
                     "使えます。"),
        "stack": ["Python", "DuckDB", "SQL", "pandas", "scikit-learn", "LightGBM", "FastAPI", "JavaScript", "GitHub Actions"],
        "code": f"{GITHUB}/sba-loan-risk",
        "demo": "https://arnav-sinha01.github.io/sba-loan-risk/",
        "writeup": (f"{GITHUB}/sba-loan-risk/blob/main/MODEL_CARD.md", L("Model card", "モデルカード")),
        "media": {"img": "sba-demo", "alt": L("The SBA Loan Risk demo page scoring an application in the browser",
                                              "SBA Loan Riskのデモページ：ブラウザで申請をスコアリングしている様子")},
        "stats": [
            ("0.080", L("PR-AUC on the test years; a random ranking scores 0.025", "テスト期間のPR-AUC（無作為な順位付けは0.025）")),
            ("33.1%", L("of charge-offs fall in the riskiest tenth of loans", "リスク上位10%の融資に含まれる貸し倒れの割合")),
            ("87,605", L("test loans from 2022–23, scored once", "件の2022〜23年のテスト融資（評価は1回のみ）")),
            ("{tests}", L("automated tests, including a browser-against-Python parity test", "件の自動テスト（ブラウザ版とPython版の一致テストを含む）")),
        ],
        "problem": [
            L("The SBA publishes every 7(a) loan it has guaranteed, with how it ended. Many public analyses of this data "
              "report near-perfect scores, because they use fields that are only filled in after a loan fails, or split "
              "loans at random so the model learns from the future. I wanted the honest version: what can be predicted "
              "on the day of approval, tested on years the model never saw.",
              "SBAは保証したすべての7(a)融資とその結末を公開しています。このデータの公開分析の多くはほぼ完璧なスコアを示しますが、"
              "それは貸し倒れの後に記入される項目を使ったり、無作為に分割して未来の情報で学習したりしているためです。承認日の時点で"
              "何が予測できるのかを、学習に使っていない年で正直に確かめたいと考えました。"),
        ],
        "built": [
            (L("One feature path", "特徴量は1か所で"),
             L("The four public files are loaded into DuckDB, and the same SQL builds the features for training and for "
               "the scoring service. A parity test checks that they agree.",
               "4つの公開ファイルをDuckDBに読み込み、学習とスコアリングの両方で同じSQLを使って特徴量を作ります。一致するかは"
               "テストで確認しています。")),
            (L("Splits by year", "年で分割"),
             L("Train on loans approved 2010–16, tune on 2017, compare and calibrate on 2018, report the COVID years "
               "2019–21 apart, and score 2022–23 once.",
               "2010〜16年の承認分で学習、2017年で調整、2018年で比較と較正、COVID期間の2019〜21年は別に報告し、2022〜23年は"
               "1回だけ評価。")),
            (L("Leak audit", "リーク監査"),
             L("Loan term is not a whole number of years for 86% of charged-off loans and 13% of repaid ones, because it "
               "is rewritten after a loan fails. That field, the secondary-market flag and blank business ages were "
               "removed or neutralised.",
               "融資期間は、貸し倒れた融資の86%で整数年ではなく、完済した融資では13%でした。貸し倒れ後に書き換えられるためです。"
               "この項目、二次市場フラグ、空欄の事業年数は除外するか、影響が出ないようにしました。")),
            (L("Two models, one rule", "2つのモデルと1つのルール"),
             L("A calibrated logistic regression and LightGBM. A rule fixed in advance kept the simpler model unless "
               "LightGBM was clearly better on 2018.",
               "確率を較正したロジスティック回帰とLightGBM。2018年でLightGBMが明らかに上回らない限りシンプルな方を選ぶ、と"
               "事前に決めていました。")),
            (L("Scoring", "スコアリング"),
             L("A FastAPI service and a CLI return a probability, a risk tenth and the three inputs that raised the score "
               "most. The same model runs in the browser from a 14 KB file of weights, checked against Python in CI.",
               "FastAPIサービスとCLIが、確率、リスクの十分位、スコアを最も上げた3つの入力を返します。同じモデルが14KBの重み"
               "ファイルからブラウザでも動き、CIでPython版と一致するか確認しています。")),
        ],
        "checked": [
            L("Test: 87,605 loans approved from October 2021 to September 2023, of which 2.5% were charged off within "
              "36 months. Scored once. Intervals come from a bootstrap over weeks of approval.",
              "テストは2021年10月〜2023年9月に承認された87,605件で、そのうち2.5%が36か月以内に貸し倒れになりました。評価は"
              "1回のみで、区間は承認週ごとのブートストラップで求めています。"),
        ],
        "chart": {
            "title": L("Actual charge-off rate by tenth of test loans, safest to riskiest",
                       "テスト融資の十分位ごとの実際の貸し倒れ率（安全→高リスク）"),
            "unit": "%", "max": 9, "decimals": 2, "vertical": True,
            "rows": [(str(i + 1), v, L(f"Predicted {p}%", f"予測 {p}%")) for i, (v, p) in enumerate([
                (0.16, "0.31"), (0.33, "0.54"), (0.83, "0.74"), (1.26, "0.94"), (1.55, "1.18"),
                (1.78, "1.46"), (2.58, "1.81"), (3.64, "2.30"), (4.81, "3.14"), (8.37, "6.01")])],
            "hi": 9,
        },
        "results": [
            L("The actual rate rises with every tenth, from 0.16% to 8.37%: a loan in the riskiest tenth is about 50 "
              "times as likely to be charged off. LightGBM was behind on the test years (PR-AUC 0.067), so the rule's "
              "choice held.",
              "実際の貸し倒れ率は十分位ごとに上がり、0.16%から8.37%まで。最もリスクの高い10%の融資は、最も安全な10%の約50倍"
              "貸し倒れやすいことになります。テスト期間ではLightGBMが下回り（PR-AUC 0.067）、ルールによる選択は正しかったことに"
              "なります。"),
            L("The level is off. These years charged off at 2.5% against 1.8% in training, so the model predicts too low, "
              "and in use its intercept would be refitted on the latest loans whose 36 months have ended. In the COVID "
              "years LightGBM ranked better, so which model is better depends on the period.",
              "一方で水準はずれています。この期間の貸し倒れ率は2.5%で、学習期間の1.8%より高いため、モデルの予測は低めです。実運用"
              "では、36か月が経過した最新の融資で切片を再推定します。COVID期間ではLightGBMの方が順位付けに優れており、どちらが"
              "良いかは期間によって変わります。"),
        ],
        "limits": [
            L("The data is a snapshot, so a field corrected years later looks as if it was known at approval. Three were "
              "caught; others may not have been.",
              "データはある時点のスナップショットなので、何年も後に修正された項目が承認時点で分かっていたように見えます。3つは"
              "見つけましたが、他にもあるかもしれません。"),
            L("Jobs supported is self-reported and never checked. Nothing has been checked for fairness across protected "
              "groups, which the data does not record.",
              "雇用数は自己申告で検証されていません。データに記録がないため、属性による公平性は確認していません。"),
        ],
    },
    {
        "slug": "jlpt",
        "name": "JLPT Crunch",
        "kicker": L("React · TypeScript · offline web app", "React · TypeScript · オフラインWebアプリ"),
        "year": "2026",
        "tagline": L("A study app for the Japanese Language Proficiency Test, from kana up to N3, that works without a "
                     "network and keeps progress on the device.",
                     "かなからN3までのJLPT学習アプリ。ネットワークなしで動き、学習記録は端末に保存されます。"),
        "summary": L("Installable from the browser and usable offline. A build step turns open dictionaries into 3,454 "
                     "words, 612 kanji and 11,336 example sentences; reviews are scheduled around the exam date, and an "
                     "optional sync keeps a phone and a PC in step.",
                     "ブラウザからインストールでき、オフラインで使えます。公開辞書から単語3,454語、漢字612字、例文11,336文を生成し、"
                     "復習は試験日に合わせて組まれます。スマホとPCの同期も選べます。"),
        "stack": ["React", "TypeScript", "Vite", "IndexedDB (Dexie)", "Workbox", "FSRS", "zod", "Vitest", "Playwright"],
        "code": f"{GITHUB}/jlpt-crunch",
        "demo": "https://arnav-sinha01.github.io/jlpt-crunch/",
        "media": {"img": "jlpt-today", "alt": L("JLPT Crunch's Today screen with the day's reviews and lessons",
                                                "JLPT Crunchの「今日」画面：その日の復習とレッスン")},
        "gallery": [("jlpt-kanji", L("Kanji page with stroke order", "書き順付きの漢字ページ")),
                    ("jlpt-lesson", L("A grammar lesson", "文法レッスン")),
                    ("jlpt-stats", L("Study statistics", "学習の統計"))],
        "stats": [
            ("3,454", L("words, from JLPT lists joined to JMdict", "語の単語（JLPTリストとJMdictから）")),
            ("612", L("kanji with 1,689 stroke-order diagrams", "字の漢字（書き順1,689点）")),
            ("11,336", L("example sentences from Tatoeba", "文の例文（Tatoeba）")),
            ("{tests}", L("unit tests, plus a browser smoke test before every deploy", "件の単体テスト＋デプロイ前のブラウザテスト")),
        ],
        "problem": [
            L("I wanted one app for every part of the exam that works offline on a phone, keeps progress on the device "
              "without an account, and schedules reviews so that every card comes back at least once before exam day.",
              "試験のすべての分野を1つで学べ、スマホでオフラインでも使え、アカウントなしで記録を端末に残し、試験日までにすべての"
              "カードが少なくとも1回は復習に出てくるアプリが欲しいと考えました。"),
        ],
        "built": [
            (L("Content pipeline", "コンテンツの生成"),
             L("A TypeScript build step downloads the open dictionaries, joins them, splits the example sentences into "
               "words with kuromoji and writes compact JSON. Every hand-written lesson is checked against a zod schema, "
               "so a broken lesson fails the build.",
               "TypeScriptのビルド処理が公開辞書をダウンロードして結合し、kuromojiで例文を単語に分け、コンパクトなJSONを出力し"
               "ます。手書きのレッスンはすべてzodのスキーマで検証するため、壊れたレッスンがあるとビルドが失敗します。")),
            (L("Exam-aware scheduling", "試験日を考えた復習"),
             L("Reviews use FSRS, with the longest interval capped so that every card returns before the exam, more "
               "tightly as the date gets closer.",
               "復習にはFSRSを使い、試験日までにすべてのカードが戻ってくるよう、最長間隔に上限を付けています。試験が近いほど"
               "上限は短くなります。")),
            (L("Offline and sync", "オフラインと同期"),
             L("Progress lives in IndexedDB and a service worker caches the app. Optional sync goes through a private "
               "GitHub Gist with pure merge functions: the newest edit wins and deletions are kept as tombstones.",
               "記録はIndexedDBに保存し、Service Workerがアプリをキャッシュします。同期は任意で、非公開のGitHub Gistを使います。"
               "マージ処理は純粋関数で、新しい編集を優先し、削除は削除マーカー（tombstone）として残します。")),
            (L("Exam practice", "試験対策"),
             L("Timed mock tests laid out like the real sections, conjugation drills, a notebook of mistakes, and a game "
               "layer with streaks and quests.",
               "本番の構成に合わせた時間制限付きの模擬試験、活用の練習、間違いノート、連続記録やクエストのあるゲーム要素。")),
        ],
        "checked": [
            L("Every push runs a strict TypeScript check, the unit tests (scheduler, sync merge, conjugation, curriculum "
              "and content), a production build, and a Playwright test that clicks through the built app in a headless "
              "browser and fails on any console error or failed request. Only then does it deploy.",
              "プッシュのたびに、TypeScriptの厳格な型チェック、単体テスト（復習スケジュール、同期のマージ、活用、カリキュラム、"
              "コンテンツ）、本番ビルド、そしてビルド済みアプリをヘッドレスブラウザで操作し、コンソールエラーや失敗した通信が"
              "あれば失敗するPlaywrightのテストを実行します。すべて通ったときだけデプロイされます。"),
        ],
        "limits": [
            L("Content stops at N3.", "内容はN3までです。"),
            L("Sync needs your own GitHub token with gist access. Without the optional voice packs, audio uses the "
              "browser's Japanese voice.",
              "同期にはgist権限のあるGitHubトークンが必要です。音声パックを入れない場合は、ブラウザの日本語音声を使います。"),
        ],
    },
    {
        "slug": "runescan",
        "name": "RuneScan",
        "kicker": L("Vision-language models · evals · 4 GB GPU", "視覚言語モデル · 評価 · 4GB GPU"),
        "year": L("2026 · Persistent Systems mentorship", "2026年 · Persistent Systemsメンターシップ"),
        "tagline": L("Draw a box over a manga page or a web novel, and the English appears in the same spot. Everything "
                     "runs on a laptop GPU.",
                     "漫画やWeb小説の上に枠を描くと、同じ場所に英訳が表示されます。すべてノートPCのGPUで動きます。"),
        "summary": L("An offline translator for Japanese, Korean and Chinese comics and novels: OCR, then a 4-bit "
                     "vision-language model inside 4 GB of VRAM. A three-layer evaluation picked the model.",
                     "日中韓の漫画・小説のオフライン翻訳ツール。OCRの後、4GBのVRAMに収まる4ビットの視覚言語モデル（VLM）で翻訳します。"
                     "モデルは3層の評価で選びました。"),
        "stack": ["Python", "Qwen-VL (GGUF)", "LM Studio", "MangaOCR", "EasyOCR", "FastAPI", "sacrebleu", "Docker"],
        "code": f"{GITHUB}/runescan",
        "stats": [
            ("93.5%", L("of translations pass every check with Qwen3-VL-2B", "Qwen3-VL-2Bで全チェックを通過した翻訳の割合")),
            ("71.0%", L("for Qwen2.5-VL-3B, at twice the latency", "Qwen2.5-VL-3Bの場合（処理時間は2倍）")),
            ("4 GB", L("of VRAM, checked before any model is loaded", "のVRAM。モデルを読み込む前に確認")),
            ("{tests}", L("tests that run without a GPU", "件のテスト（GPUなしで実行可能）")),
        ],
        "problem": [
            L("Online translators send every page to a server. A local model avoids that, but a laptop GPU has 4 GB, and "
              "a model that doesn't fit crashes halfway through loading. Small models also fail in ways a single score "
              "hides: Japanese left in the output, the source echoed back, a refusal.",
              "オンラインの翻訳サービスはすべてのページをサーバーに送ります。ローカルモデルならそれを避けられますが、ノートPCの"
              "GPUは4GBしかなく、収まらないモデルは読み込みの途中でクラッシュします。また小型モデルは、日本語が残る、原文をそのまま"
              "返す、翻訳を拒否するなど、1つのスコアでは見えない失敗をします。"),
        ],
        "built": [
            (L("Routing and OCR", "振り分けとOCR"),
             L("A router decides whether a capture is a comic or prose. MangaOCR reads small Japanese speech bubbles and "
               "EasyOCR handles Korean, Chinese and the rest.",
               "取り込んだ画像が漫画か文章かを判定し、日本語の小さな吹き出しはMangaOCR、韓国語・中国語などはEasyOCRで読みます。")),
            (L("VRAM pre-flight", "VRAMの事前チェック"),
             L("Before loading, it adds up weights, KV cache, vision tower, runtime overhead and a 5% margin. If that "
               "won't fit, it refuses and shows the breakdown instead of crashing.",
               "読み込む前に、重み、KVキャッシュ、画像エンコーダ、実行時のオーバーヘッド、5%の余裕を合計し、収まらなければ"
               "クラッシュする代わりに内訳を示して拒否します。")),
            (L("Translate and draw", "翻訳と描画"),
             L("A Qwen-VL model in 4-bit GGUF translates through LM Studio. Each result passes the same quick checks as the "
               "eval before it is drawn over the original, in a matching background colour.",
               "4ビットGGUFのQwen-VLモデルがLM Studio経由で翻訳し、評価と同じ簡易チェックを通ったものだけを、背景色を合わせて"
               "元の位置に描画します。")),
            (L("As a service", "サービスとして"),
             L("The same core is a FastAPI service that returns 409 with the breakdown when the VRAM check refuses, with "
               "a Docker image and CI on two Python versions.",
               "同じ処理をFastAPIサービスとしても提供し、VRAMチェックで拒否したときは内訳付きで409を返します。Dockerイメージと、"
               "2つのPythonバージョンでのCIも用意しました。")),
        ],
        "checked": [
            L("31 Japanese passages with hand-written English translations, plus 13 comic pages. Each translation is "
              "scored three ways: plain code checks, an LLM judge that writes a critique before it scores, and "
              "chrF++/BLEU against the reference. Only one model is in memory at a time, so a full run fits in 4 GB.",
              "手書きの英訳を付けた日本語の文章31件と、漫画13ページで評価しました。翻訳ごとに、コードによるチェック、採点の前に"
              "講評を書くLLMジャッジ、参照訳とのchrF++/BLEUの3通りで採点します。メモリに載せるモデルは常に1つだけなので、全体の"
              "評価も4GBで動きます。"),
        ],
        "chart": {
            "title": L("Translations passing every check, 31 Japanese passages", "日本語31件で全チェックを通過した翻訳の割合"),
            "unit": "%", "max": 100, "decimals": 1,
            "rows": [
                (L("Qwen2.5-VL-3B", "Qwen2.5-VL-3B"), 71.0, L("Judge 0.597 · chrF++ 37.3 · 2.73 s", "ジャッジ0.597 · chrF++ 37.3 · 2.73秒")),
                (L("Qwen2.5-VL-3B + glossary", "Qwen2.5-VL-3B＋用語集"), 93.5, L("Judge 0.627 · chrF++ 39.0 · 2.68 s", "ジャッジ0.627 · chrF++ 39.0 · 2.68秒")),
                (L("Qwen3-VL-2B (default)", "Qwen3-VL-2B（標準）"), 93.5, L("Judge 0.677 · chrF++ 38.3 · 1.33 s", "ジャッジ0.677 · chrF++ 38.3 · 1.33秒")),
                (L("Qwen3-VL-2B + glossary", "Qwen3-VL-2B＋用語集"), 96.8, L("Judge 0.722 · chrF++ 40.8 · 1.52 s", "ジャッジ0.722 · chrF++ 40.8 · 1.52秒")),
            ],
            "hi": 2,
        },
        "results": [
            L("The smaller Qwen3-VL-2B beat the 3B model on every measure and ran twice as fast, so it is the default. A "
              "glossary of character names helped both, mostly by getting names right. On the 13 comic pages, sent "
              "straight to the model, the two were close: 69.2% against 61.5%.",
              "小さいQwen3-VL-2Bがすべての指標で3Bを上回り、速度も2倍だったため標準にしました。登場人物名の用語集は、主に名前の"
              "正確さで両方のモデルに効果がありました。漫画13ページを直接モデルに渡した評価では、69.2%と61.5%で差は小さめでした。"),
        ],
        "limits": [
            L("31 passages is enough to choose between two models, not to quote a general quality score.",
              "31件はモデルを比べるには十分ですが、一般的な品質の数値として示すには少なすぎます。"),
            L("The comic and novel data is copyrighted, so only three public-domain passages are in the repo. Windows "
              "only.",
              "漫画と小説のデータは著作物のため、リポジトリにはパブリックドメインの3件だけを入れています。Windows専用です。"),
        ],
    },
    {
        "slug": "memoforge",
        "name": "MemoForge",
        "kicker": L("Local LLM · RAG with citations · API", "ローカルLLM · 出典付きRAG · API"),
        "year": "2025 – 2026",
        "tagline": L("Lecture notes in, flashcards and cited answers out, on a model that runs on your own machine.",
                     "講義ノートからフラッシュカードと出典付きの回答を作ります。モデルは自分のPCで動きます。"),
        "summary": L("Turns PDF, Word, PowerPoint and Excel notes into flashcards, summaries and Anki decks, and answers "
                     "questions about them with the passages it used. A desktop app and a REST API in Docker.",
                     "PDF・Word・PowerPoint・Excelのノートをフラッシュカード、要約、Ankiデッキに変換し、ノートへの質問には根拠の"
                     "箇所を示して答えます。デスクトップアプリとDockerで動くREST APIがあります。"),
        "stack": ["Python", "Ollama", "FastAPI", "BM25", "embeddings", "PyMuPDF", "pytest", "Docker"],
        "code": f"{GITHUB}/MemoForger",
        "stats": [
            ("100%", L("of chunks give a valid pack with Qwen2.5-3B, up from 45%", "のチャンクで有効な出力（以前は45%）")),
            ("6.0 s", L("median per chunk, down from 31.5 s", "チャンクあたりの中央値（以前は31.5秒）")),
            ("94.6%", L("of answers cite a passage that contains the answer", "の回答が正答を含む箇所を引用")),
            ("{tests}", L("tests, 79% coverage", "件のテスト（カバレッジ79%）")),
        ],
        "problem": [
            L("Making flashcards from slides takes longer than studying them. Cloud tools do it but need your documents. "
              "Small local models keep them private but return broken JSON, or answer confidently about things the "
              "notes never say.",
              "スライドからフラッシュカードを作るのは、勉強そのものより時間がかかります。クラウドのツールならできますが、資料を"
              "渡す必要があります。ローカルの小型モデルなら資料は手元に残りますが、壊れたJSONを返したり、ノートにないことを自信"
              "ありげに答えたりします。"),
        ],
        "built": [
            (L("Parsing and chunking", "解析と分割"),
             L("A parser per format, and overlapping word windows so a sentence cut at a boundary still appears whole in "
               "one chunk. Image-only pages go to a vision model.",
               "形式ごとのパーサーと、重なりのある単語ウィンドウで分割し、境界で切れた文も必ずどこかのチャンクに丸ごと入るように"
               "します。画像だけのページは視覚言語モデルに渡します。")),
            (L("Schema and retries", "スキーマと再試行"),
             L("The model must reply with JSON in a fixed schema. Replies are cleaned and retried, up to three calls per "
               "chunk, and empty replies are reported as failures rather than turned into placeholder cards.",
               "モデルには決まったスキーマのJSONで答えさせ、整形と再試行（1チャンク最大3回）を行います。空の返答はダミーのカード"
               "にせず、失敗として報告します。")),
            (L("Ask your notes", "ノートに質問"),
             L("150-word passages ranked by BM25 and by embeddings, merged with reciprocal rank fusion. Citations must "
               "point at passages the model was given, and the prompt checks the question for false premises.",
               "150語ごとの箇所をBM25と埋め込みで順位付けし、Reciprocal Rank Fusionで統合。引用はモデルに渡した箇所だけを指す"
               "必要があり、プロンプトで質問の誤った前提も確認します。")),
            (L("Review and export", "確認と書き出し"),
             L("Cards can be edited in the desktop app before export to Anki, Word, PDF, PowerPoint, CSV or JSON.",
               "カードはデスクトップアプリで編集してから、Anki・Word・PDF・PowerPoint・CSV・JSONに書き出せます。")),
        ],
        "checked": [
            L("Model choice: the real pipeline on 20 fixed passages, both models with the same settings. Q&amp;A: SQuAD "
              "2.0, six Wikipedia articles as the notes, 100 answerable questions, 50 written to look answerable when "
              "they aren't, and 50 about other articles. The test set was run once; three other articles were used "
              "while tuning.",
              "モデル選定は、固定した20件の文章で実際のパイプラインを同じ設定で比較。質問応答はSQuAD 2.0で、Wikipedia記事6本を"
              "ノートとし、答えられる質問100問、答えられそうで答えられない質問50問、別の記事についての質問50問で評価しました。"
              "テストは1回のみで、調整には別の3記事を使っています。"),
        ],
        "chart": {
            "title": L("Chunks that produced a valid study pack, 20 passages", "有効な学習パックを生成できたチャンクの割合（20件）"),
            "unit": "%", "max": 100,
            "rows": [
                (L("qwen3-vl:2b (old default)", "qwen3-vl:2b（旧標準）"), 45, L("31.5 s median per chunk", "中央値31.5秒/チャンク")),
                (L("qwen2.5:3b (new default)", "qwen2.5:3b（新標準）"), 100, L("6.0 s median per chunk", "中央値6.0秒/チャンク")),
            ],
            "hi": 1,
        },
        "results": [
            L("The old default was a reasoning model that often spent its whole token budget thinking and returned "
              "nothing. The plain 3B never failed and is 5.3 times faster. The eval also exposed a Windows bug: "
              "<code>localhost</code> tried IPv6 first and cost about 2 s per call, so the default became 127.0.0.1.",
              "旧標準は推論型のモデルで、トークンを考えることに使い切って何も返さないことがよくありました。通常の3Bは一度も失敗せず、"
              "5.3倍速くなりました。評価中にWindowsの不具合も見つかりました。<code>localhost</code>がまずIPv6を試し、1回の呼び出し"
              "ごとに約2秒かかっていたため、標準を127.0.0.1に変えています。"),
            L("On the Q&amp;A test, 94.6% of answers cite a passage containing the answer and 98% of questions about other "
              "articles are declined. F1 on answerable questions is 0.667.",
              "質問応答のテストでは、回答の94.6%が正答を含む箇所を引用し、別の記事についての質問の98%を正しく断りました。"
              "答えられる質問でのF1は0.667です。"),
        ],
        "limits": [
            L("It declines only 56% of the questions written to look answerable. Plain BM25 beat embeddings here, because "
              "SQuAD questions reuse the paragraph's words; I'd want a benchmark with reworded questions before changing "
              "the hybrid default.",
              "答えられそうで答えられない質問は56%しか断れていません。またこのデータではBM25単独の方が埋め込みより良い結果でした。"
              "SQuADの質問は段落の言葉をそのまま使うためで、ハイブリッドの標準を変える前に、言い換えた質問での評価が必要です。"),
        ],
    },
    {
        "slug": "rti",
        "name": "RTI Router",
        "kicker": L("Multilingual NLP · leak-free evaluation", "多言語NLP · リークのない評価"),
        "year": "2025 – 2026",
        "tagline": L("Sends Right to Information applications, written in Bengali or English, to the government authority "
                     "that should answer them, and hands unsure ones to a person.",
                     "ベンガル語または英語で書かれた情報公開（RTI）の申請を、答えるべき政府機関に振り分けます。自信がないものは人に"
                     "回します。"),
        "summary": L("Routes applications to 20 central authorities with multilingual embeddings trained only on English. "
                     "An audit of my first version found it was matching label names, so I rebuilt the evaluation.",
                     "英語だけで学習した多言語の埋め込みで、申請を20の中央政府機関に振り分けます。最初の版がラベル名を照合していた"
                     "だけだと分かり、評価を作り直しました。"),
        "stack": ["Python", "multilingual-e5", "sentence-transformers", "scikit-learn", "FastAPI", "Streamlit", "Docker"],
        "code": f"{GITHUB}/Prompt-Based-Classification-of-RTI-Applications-in-Bengali-Language",
        "stats": [
            ("71.7%", L("on hand-written Bengali, never trained on Bengali", "手書きのベンガル語での正解率（ベンガル語は未学習）")),
            ("5%", L("for TF-IDF on the same queries, which is chance", "同じ質問でのTF-IDF（偶然と同じ）")),
            ("58%", L("of Bengali queries auto-routed, all of them correctly", "のベンガル語を自動で振り分け、すべて正解")),
            ("{tests}", L("tests, 89% coverage", "件のテスト（カバレッジ89%）")),
        ],
        "problem": [
            L("Under India's RTI Act, an application that reaches the wrong office is transferred, which can take weeks. "
              "The 20 authorities covered here received 76.3% of the 2.93 million applications to the central "
              "government in 2016–2019. Many people write in Bengali, and there is no labelled Bengali data to train on.",
              "インドのRTI法では、間違った機関に届いた申請は転送され、数週間かかることもあります。対象の20機関は、2016〜2019年に"
              "中央政府へ出された293万件の申請の76.3%を受けています。ベンガル語で書く人も多いのに、学習に使えるラベル付きの"
              "ベンガル語データはありません。"),
        ],
        "built": [
            (L("Shared embedding space", "共通の埋め込み空間"),
             L("multilingual-e5 puts Bengali and English in the same space, so a classifier trained on English can read "
               "Bengali.",
               "multilingual-e5はベンガル語と英語を同じ空間に置くため、英語で学習した分類器でもベンガル語を扱えます。")),
            (L("Two views, blended", "2つの見方を組み合わせる"),
             L("A logistic regression trained on English, and a zero-shot prior from each authority's remit, blended with "
               "a weight per language chosen on validation.",
               "英語で学習したロジスティック回帰と、各機関の所管事項から作るゼロショットの事前分布を、検証データで選んだ言語別の"
               "重みで組み合わせます。")),
            (L("Confidence gate", "確信度のしきい値"),
             L("Below a confidence of 0.20 the application is marked for a person, with the top three authorities as "
               "suggestions.",
               "確信度が0.20未満の申請は人の確認に回し、上位3つの機関を候補として示します。")),
            (L("Service", "サービス"),
             L("A FastAPI service with a batch endpoint, a Streamlit demo, and a Docker image with the encoder inside, "
               "so it runs offline.",
               "一括処理にも対応したFastAPIサービス、Streamlitのデモ、エンコーダを含むDockerイメージ（オフラインで動作）。")),
        ],
        "checked": [
            L("My first version scored 100%, and an audit showed why: 92.2% of its template queries contained the name of "
              "the authority they were labelled with, so even TF-IDF scored 100%. I rebuilt the data so no query names "
              "its authority (a unit test checks this), held out whole templates and topics, and added 40 English and "
              "60 Bengali queries written by hand.",
              "最初の版のスコアは100%でしたが、調べると理由が分かりました。テンプレート文の92.2%が、ラベルとなる機関の名前をそのまま"
              "含んでいたため、TF-IDFでも100%になっていたのです。どの文にも機関名が入らないようにデータを作り直し（単体テストで確認）、"
              "テンプレートと話題を丸ごとテスト用に分け、手書きの英語40問とベンガル語60問を加えました。"),
            L("Bengali validation queries were added after my first test run, so the test sets have been scored twice. The "
              "numbers here are from the second run.",
              "ベンガル語の検証用データは最初のテストの後に追加したため、テストは2回実施しています。ここの数値は2回目のものです。"),
        ],
        "chart": {
            "title": L("Accuracy on 60 hand-written Bengali applications", "手書きのベンガル語の申請60件での正解率"),
            "unit": "%", "max": 100, "decimals": 1,
            "rows": [
                (L("TF-IDF + logistic regression", "TF-IDF＋ロジスティック回帰"), 5.0, L("Chance level: it can't match across scripts", "偶然と同じ。文字体系をまたいで照合できない")),
                (L("e5 zero-shot, descriptions only", "e5ゼロショット（説明文のみ）"), 46.7, L("No training examples", "学習例なし")),
                (L("e5 + logistic regression", "e5＋ロジスティック回帰"), 73.3, L("75.0% on hand-written English", "手書きの英語では75.0%")),
                (L("Hybrid, served", "ハイブリッド（本番）"), 71.7, L("80.0% on hand-written English; right authority in top 3 for 82% of Bengali",
                                                                   "手書きの英語では80.0%、ベンガル語の82%で上位3つに正解を含む")),
            ],
            "hi": 3,
        },
        "results": [
            L("The served hybrid gets 80% of hand-written English and 71.7% of Bengali, within two points of the best "
              "Bengali model while best on English. At the 0.20 threshold it auto-routes 58% of Bengali queries, all of "
              "them correct, and sends the rest to a person.",
              "本番のハイブリッドは、手書きの英語で80%、ベンガル語で71.7%。英語では最も良く、ベンガル語でも最良のモデルとの差は"
              "2ポイント以内です。しきい値0.20では、ベンガル語の58%を自動で振り分けてすべて正解し、残りは人に回します。"),
        ],
        "limits": [
            L("The hand-written test sets are small (40 English, 60 Bengali), and they have been scored twice.",
              "手書きのテストデータは少なく（英語40件、ベンガル語60件）、2回評価しています。"),
            L("It covers the 20 busiest central authorities, not state ones.",
              "対象は申請の多い中央政府の20機関のみで、州の機関は含みません。"),
        ],
    },
]


# ---------------------------------------------------------------------------------------------------------------
# The desk home page: the words around each interactive piece. Numbers come from the project data above.

DESK = {
    "lede": L("I build AI that reads documents, then I check that it really works.",
              "書類を読むAIを作り、それが本当に機能するかを確かめています。"),
    "sub": L("I'm a final-year computer science student, graduating in 2027. I also make games and study Japanese. "
             "I'm open to full-time and freelance work, remote or in Japan, and happy to talk with teams anywhere.",
             "コンピューターサイエンス専攻の最終学年で、2027年に卒業予定です。ゲーム制作と日本語の勉強もしています。"
             "正社員・フリーランスのどちらでも、リモートまたは日本でのお仕事を希望しています。どの国のチームからのご連絡も"
             "歓迎します。"),
    "lamp": L("Dark mode", "ダークモード"),
    "cta_work": L("See my projects", "プロジェクトを見る"),
    "cta_cv": L("Download CV", "英文CV（PDF）"),
    "try": L("Try the demo", "デモを試す"),
    "how": L("How it works", "仕組みを見る"),
    "open": L("Open the demo", "デモを開く"),
    "open_aria": L("Open the {name} demo", "{name}のデモを開く"),
    "here": L("Try it here", "ここで試せます"),
    "email": L("Email me", "メールを送る"),
    "code": L("Code", "コード"),
    "case": L("Case study", "詳しく見る"),
    "play": L("Play", "再生"),
    "pause": L("Pause", "一時停止"),
    "docflow": {
        "big": L("Typing receipts into a computer is slow, and mistakes slip in. DocFlow reads the photo, checks that "
                 "the sums add up, and asks a person only when something looks wrong.",
                 "レシートを手で入力するのは時間がかかり、ミスも起きます。DocFlowは写真を読み取って計算が合うかを確かめ、"
                 "おかしな点があるときだけ人に確認を頼みます。"),
        "say": L("The small model I fine-tuned gets the total right on <b>85 of 100</b> photos. One six times its size "
                 "gets 67.",
                 "自分でファインチューニングした小さなモデルは、100枚中<b>85枚</b>で合計金額を正しく読みます。6倍の"
                 "大きさのモデルは67枚です。"),
        "clip": L("The review screen, recorded.", "レビュー画面の録画。"),
        "receipt_head": (L("A REAL TEST RECEIPT", "本物のテスト用レシート"),
                         L("as the computer first read it", "コンピューターが最初に読んだまま")),
        # Lines of cord-014 as RapidOCR read them, misreadings included ("Hushroom", "Chanonile").
        "items": [("1 Red Velvet Cheese Slc", "38,000"), ("1 Chicken Baked Rice", "55,000"), ("1 Fish n Chips", "65,000"),
                  ("1 Hushroom Soup", "35,000"), ("1 Chanonile", "25,000"), ("1 Iced Tea", "20,000")],
        # (label on the receipt, field name, value); the coupon is printed but missing from the record.
        "fields": [("Subtotal", "subtotal", "238,000"), ("Service", "service", "17,850"), ("PB1 (tax)", "tax", "25,585"),
                   ("TOTAL", "total", "281,435")],
        "after": [("Coupon", "100,000", True), ("Cash", "200,000", False), ("Change", "18,565", False)],
        "record": L("Record", "抽出結果"),
        "names": {"subtotal": L("subtotal", "小計"), "service": L("service", "サービス料"), "tax": L("tax", "税"),
                  "total": L("total", "合計")},
        "sum": L("238,000 + 17,850 + 25,585 = 281,435", "238,000 + 17,850 + 25,585 = 281,435"),
        "hanko": L("Checked", "検査済"),
        "odd": L("Cash and change don't match the total, so DocFlow sent this one to a person. The 100,000 coupon "
                 "explains the gap, so a reviewer can approve it.",
                 "現金とお釣りが合計と合わないため、DocFlowはこのレシートを人の確認に回しました。100,000のクーポンで"
                 "差の説明がつくので、確認する人が承認できます。"),
        "again": L("Scan it again", "もう一度読み取る"),
    },
    "sba": {
        "big": L("Which small businesses will fail to repay their loan? My model ranks them using only what a bank "
                 "knows on day one.",
                 "どの中小企業が融資を返せなくなるのか。私のモデルは、銀行が融資の初日に分かる情報だけで順位をつけます。"),
        "say": L("You're the bank. Slide to turn away the riskiest loans and see how many failures you avoid.",
                 "あなたが銀行です。スライダーでリスクの高い融資から断り、貸し倒れをどれだけ避けられるか見てみてください。"),
        "demo": L("Score a loan", "融資のリスクを判定する"),
        "clip": L("The live demo, recorded.", "公開中のデモの録画。"),
        "aria": L("1,000 dots in ten columns, safest to riskiest. Failed loans per hundred: {list}.",
                  "安全な順に10列、1,000個の点。100件あたりの貸し倒れ：{list}。"),
        "tell0": L("Point at a column, or tap it to turn away everything from there up.",
                   "列を指すと説明が出ます。タップすると、その列から右をすべて断ります。"),
        "tell": L("Group {g} of 10: {r}% of these loans failed.", "10グループ中{g}番目：この融資の{r}%が貸し倒れになりました。"),
        "table": L("The same numbers as a table", "同じ数値を表で見る"),
        "th": (L("Group, safest to riskiest", "グループ（安全→高リスク）"), L("Loans that failed", "貸し倒れ率")),
        "label": L("Turn away the riskiest {out} of 10 groups", "リスクの高い順に{out}グループを断る（10グループ中）"),
        "res": L("You avoid <b>{a}%</b> of the failures and turn away {n}% of borrowers.",
                 "貸し倒れの<b>{a}%</b>を避け、借り手の{n}%を断ることになります。"),
        "cap": L("Each column shows 100 loans at the failure rate measured for that tenth of 87,605 test loans (2022 to "
                 "2023), rounded. Red loans failed.",
                 "各列は100件の融資です。2022〜2023年のテスト用融資87,605件を10等分し、それぞれで実際に測った貸し倒れ率を"
                 "丸めて表しています。赤い点が貸し倒れです。"),
    },
    "jlpt": {
        "big": L("The study app I built for the Japanese exam I was taking. Words, kanji, listening and mock tests in "
                 "one place, even without internet.",
                 "自分が受ける日本語の試験のために作った学習アプリです。単語、漢字、聴解、模擬試験をひとつにまとめ、"
                 "ネットがなくても使えます。"),
        "say": L("3,454 words and 612 kanji. I sat JLPT N3 in December 2026 and I'm waiting for the result.",
                 "単語3,454語と漢字612字。2026年12月にJLPT N3を受験し、今は結果を待っています。"),
        "demo": L("Open the app", "アプリを開く"),
        "clip": L("The app, recorded.", "アプリの録画。"),
        "aria": L("Stroke order of a kanji", "漢字の筆順"),
        "draw": L("Draw it", "書き順を見る"),
        "next": L("Next kanji", "次の漢字"),
        "wipe": L("Erase mine", "自分の線を消す"),
        "pen": L("Trace the strokes with your mouse or finger.", "マウスか指で、筆順どおりになぞってみてください。"),
    },
    "runescan": {
        "big": L("Read Japanese, Korean and Chinese comics in English. It runs on an ordinary gaming laptop, so nothing "
                 "you read leaves your computer.",
                 "日本語・韓国語・中国語の漫画を英語で読めます。普通のゲーミングノートPCで動くので、読んでいる内容がPCの外に"
                 "出ることはありません。"),
        "say": L("The model I picked passed <b>93.5%</b> of the translation tests. A bigger one got 71%.",
                 "選んだモデルは翻訳テストの<b>93.5%</b>に合格しました。より大きいモデルは71%でした。"),
        "lens": L("Show the English translation", "英訳を表示"),
        "jp": "このレシート、<br>合計が合わない！",
        "en": L("This receipt<br>doesn't add up!", "This receipt<br>doesn't add up!"),
        "cap": L("Move over the bubble, or tap it. Drawn and translated for this page; it isn't model output.",
                 "吹き出しにカーソルを重ねるか、タップしてください。このページのために描いて訳したもので、モデルの出力では"
                 "ありません。"),
    },
    "rti": {
        "say": L("In India, anyone can ask the government for information, but the request has to reach the right "
                 "department. This reads a request written in Bengali and picks one of 20. Each envelope below is one "
                 "of the 60 test requests.",
                 "インドでは誰でも政府に情報の開示を請求できますが、請求は正しい政府機関に届かなければなりません。これは"
                 "ベンガル語で書かれた請求を読み、20の機関から1つを選びます。下の封筒1つが、テスト用の請求60件のうちの1件です。"),
        "a": L("Simple word matching: <b>3 of 60</b> correct.", "単純な単語の一致：60件中<b>3件</b>正解。"),
        "b": L("My router: <b>43 of 60</b> correct.", "自作の振り分けモデル：60件中<b>43件</b>正解。"),
        "to_b": L("Switch to my router", "自作の振り分けモデルに切り替える"),
        "to_a": L("Back to word matching", "単語の一致に戻す"),
        "counts": (3, 43, 60),
    },
    "memoforge": {
        "say": L("Drop in your lecture notes and get flashcards back. It runs on your own computer, and its answers show "
                 "which part of the notes they came from.",
                 "講義ノートを入れると、単語カードができあがります。自分のPCで動き、答えにはノートのどの部分から取ったかが"
                 "示されます。"),
        "q": L("Why keep a test set locked away until the end?", "テストデータを最後まで封印しておくのはなぜ？"),
        "a": L("Every peek lets you tune to it. After enough peeks, the score is about you, not the model.",
               "見るたびに、それに合わせて調整してしまうから。何度も見れば、スコアはモデルではなく自分の調整の結果になる。"),
        "q_label": L("Question", "質問"),
        "a_label": L("Answer", "答え"),
        "by": L("A card written for this page, in MemoForge's format.", "このページ用に書いたカードです（MemoForgeの形式）。"),
    },
    "nums": [
        ("docflow", L("of receipt totals read correctly from phone photos, by a small AI model I fine-tuned",
                      "スマホで撮ったレシートの合計金額を、自分でファインチューニングした小さなAIモデルが正しく読み取った割合")),
        ("sba", L("of failed loans were in the 10% my model called riskiest",
                  "モデルが「最もリスクが高い」とした10%の融資に入っていた貸し倒れの割合")),
        ("runescan", L("of test translations passed every check, on an ordinary gaming laptop",
                       "普通のゲーミングノートPCで、すべてのチェックに合格したテスト翻訳の割合")),
        ("rti", L("of Bengali requests sent to the right government department, by a model trained only on English",
                  "英語だけで学習したモデルが、ベンガル語の請求を正しい政府機関に振り分けた割合")),
    ],
    # The RPG (F:/UnityProjects/OvergearedChronicles): 124,825 lines of C# in Scripts and 790 in Editor, Dec 2026.
    # The map on the page is a sample written for it (desk.js), not the game.
    "game": {
        "title": L("Game development", "ゲーム開発"),
        "big": L("I'm building Overgeared, an original top-down RPG in Unity. The world is built by code, characters "
                 "find their own way around it, and automated tests walk through the game looking for bugs.",
                 "Unityで、オリジナルの見下ろし型RPG「Overgeared」を作っています。ワールドはコードで組み立てられ、"
                 "キャラクターは自分で道を探して動き、自動テストがゲームを巡ってバグを探します。"),
        "say": L("About <b>120,000 lines</b> of C#, for Windows and Android. The pixel-art world is made for the game, "
                 "and its sound effects are generated in code.",
                 "C#で約<b>12万行</b>。WindowsとAndroidで動きます。ワールドのドット絵はこのゲームのために作ったもので、"
                 "効果音もコードで生成しています。"),
        "tech": [("unity", L("Unity", "Unity")), ("csharp", L("C#", "C#")), ("worlds", L("Random worlds", "自動生成マップ"))],
        "here": L("Play it here", "ここで遊べます"),
        "aria": L("A small game map. Click a spot, or use the arrow keys, to walk there and collect the coins.",
                  "小さなゲームのマップです。行きたい場所をクリックするか矢印キーで歩き、コインを集めます。"),
        "start": L("Click anywhere and the character works out how to get there.",
                   "どこかをクリックすると、キャラクターが自分で道を見つけて向かいます。"),
        "go": L("Click anywhere and the character works out how to get there. {c} of 5 coins.",
                "どこかをクリックすると、キャラクターが自分で道を見つけて向かいます。コイン{c}/5枚。"),
        "win": L("All 5 coins. Nicely done.", "5枚すべて集めました。お見事です。"),
        "no": L("No way to reach that spot. Try another.", "そこへ行く道はありません。別の場所を試してください。"),
        "new": L("Make a new world", "新しいワールドを作る"),
        "cap": L("A small sample made for this page, using two ideas from the RPG: random maps and A* pathfinding.",
                 "このページ用に作った小さなサンプルです。RPGの2つの仕組み、ランダムなマップ生成とA*経路探索を使っています。"),
    },
    # Each trait is backed by something on the page: the RTI v1 leak (its README), the test total, the stacks.
    "with": {
        "title": L("What I'm like to work with", "私の働き方"),
        "traits": [
            (L("I'll tell you when I got it wrong", "間違えたときは、そう伝えます"),
             L("My first RTI router scored 100%. That looked too good, so I dug in: the test requests named the "
               "department they were meant for. I rebuilt the test and published the real score, 71.7%. I've caught "
               "the same kind of leak in loan data and in a receipt split.",
               "最初に作ったRTIの振り分けモデルは100%を出しました。良すぎると思って調べると、テスト用の請求に宛先の機関名が"
               "書かれていました。テストを作り直し、本当のスコア71.7%を公開しました。同じ種類のリーク（答えの混入）は、"
               "融資データとレシートのデータ分割でも見つけています。")),
            (L("I don't stop at \"it runs\"", "「動いた」で終わりにしません"),
             L("My six main projects have {tests} automated tests between them, and they run on every change. If "
               "something breaks, I want to be the first to know, not the person using it.",
               "主な6つのプロジェクトには合計{tests}件の自動テストがあり、変更のたびに実行されます。何かが壊れたら、"
               "使う人より先に自分が気づきたいからです。")),
            (L("I learn what the job needs", "必要なことは学びます"),
             L("Python for the models, TypeScript for the study app, C# for the game, and Japanese, because I'd like "
               "to work in Japan one day.",
               "モデルにはPython、学習アプリにはTypeScript、ゲームにはC#を使いました。日本語も勉強しています。いつか日本で"
               "働きたいからです。")),
            (L("I make things clear", "分かりやすく伝えます"),
             L("Each of my six main projects has a page with a plain explanation, the code, and a list of what it "
               "can't do yet. You shouldn't need me in the room to understand my work.",
               "主な6つのプロジェクトには、それぞれ分かりやすい説明、コード、まだできないことの一覧をまとめたページが"
               "あります。私がその場にいなくても、仕事の中身が分かるようにしています。")),
        ],
        "note": L("Away from the keyboard, I volunteered with a registered NGO, handing out food and clothes and helping "
                  "with welfare surveys.",
                  "パソコンを離れたところでは、登録NGOのボランティアとして食料や衣類の配布、福祉調査の手伝いをしました。"),
    },
    "credits": L("Kanji strokes: KanjiVG, CC BY-SA 3.0. Receipt photos and text: CORD-v2, CC BY 4.0. Logos: Simple "
                 "Icons, CC0; each belongs to its owner. Fonts: Familjen Grotesk and Sometype Mono, SIL Open Font "
                 "License.",
                 "漢字の筆順：KanjiVG（CC BY-SA 3.0）。レシートの写真と文字：CORD-v2（CC BY 4.0）。ロゴ：Simple Icons（CC0。"
                 "各ロゴの権利は各社に帰属）。フォント：Familjen Grotesk、Sometype Mono（SIL Open Font License）。"),
}
