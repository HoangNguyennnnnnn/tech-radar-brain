# 🎤 KỊCH BẢN THUYẾT TRÌNH (BẢN WORD: NHẬT - ROMAJI - VIỆT)

---

## Slide 1 — Trang bìa (1 phút)
**🇯🇵 Tiếng Nhật:**
研修で構築した「セカンドブレイン」システムをご紹介します。
これは、Andrej Karpathy 氏が提唱した「LLM-Wiki パターン」を実装したものです。
AI が知識を一度だけ編纂し、Markdown ウィキとして維持し続けます。

**🗣️ Romaji:**
Kenshuu de kouchiku shita "Sekando Burein" shisutemu o goshoukai shimasu.
Kore wa, Andrej Karpathy shi ga teishou shita "LLM-Wiki Pataan" o jisou shita mono desu.
AI ga chishiki o ichido dake hensan shi, Markdown wiki to shite iji shi tsudzukemasu.

**🇻🇳 Tiếng Việt:**
Xin giới thiệu hệ thống "Second Brain" mà chúng tôi đã xây dựng trong đợt thực tập.
Đây là bản thực thi của mô hình LLM-Wiki do Andrej Karpathy đề xuất.
AI sẽ biên soạn kiến thức chỉ một lần duy nhất và duy trì nó dưới dạng mạng lưới Wiki Markdown.

---

## Slide 2 — Đặt vấn đề: Giới hạn của RAG truyền thống (1.5 phút)
**🇯🇵 Tiếng Nhật:**
現在主流の RAG 技術には限界があります。
質問のたびに大量のデータ断片から無理やり検索するため、データが増えるほどノイズが混ざり、本当に必要な情報が見つからなくなります。
また、毎回大量のデータを処理するためコストもかさみます。

**🗣️ Romaji:**
Genzai shuryuu no RAG gijutsu ni wa genkai ga arimasu.
Shitsumon no tabi ni tairyou no deeta dappen kara muriyari kensaku suru tame, deeta ga fueru hodo noizu ga mazari, hontou ni hitsuyou na jouhou ga mitsukaranaku narimasu.
Mata, maikai tairyou no deeta o shori suru tame kosuto mo kasamimasu.

**🇻🇳 Tiếng Việt:**
Hiện tại, công nghệ RAG truyền thống đang bộc lộ nhiều giới hạn. 
Việc băm nhỏ dữ liệu và tìm kiếm lại từ đầu khiến cho kho dữ liệu càng lớn, thông tin càng bị nhiễu. Bạn sẽ thấy AI hay trả lời sai hoặc bảo không tìm thấy dữ liệu.
Ngoài ra, việc xử lý đi xử lý lại dữ liệu tốn rất nhiều chi phí.

---

## Slide 3 — Giải pháp: LLM-Wiki & Số liệu thực chứng (2 phút)
**🇯🇵 Tiếng Nhật:**
そこで私たちは、AI に情報を「一度だけ」整理させ、体系的な Wiki を作らせる手法をとりました。
実際に、人間が作成した23問の厳密なテストデータ（Golden Set）で比較したところ、
従来の RAG が 35% しか正解を見つけられなかったのに対し、本システムは 96% の精度で正確に情報を引き出しました。

**🗣️ Romaji:**
Sokode watashitachi wa, AI ni jouhou o "ichido dake" seiri sase, taikeiteki na Wiki o tsukuraseru shuhou o torimashita.
Jissai ni, ningen ga sakusei shita 23-mon no genmitsu na tesuto deeta (Golden Set) de hikaku shita tokoro,
Juuraigata no RAG ga 35% shika seikai o mitsukerarenakatta no ni taishi, hon shisutemu wa 96% no seido de seikaku ni jouhou o hikidashimashita.

**🇻🇳 Tiếng Việt:**
Để giải quyết vấn đề đó, chúng tôi cho AI đóng vai trò như biên tập viên: đọc và tổng hợp kiến thức thành trang Wiki chỉ một lần duy nhất.
Khi chúng tôi chạy thử nghiệm nghiêm ngặt trên bộ 23 câu hỏi chuẩn (Golden Set) do con người tạo ra, kết quả rất rõ ràng:
RAG thông thường chỉ tìm đúng được 35%, trong khi hệ thống của chúng tôi đạt độ chính xác lên tới 96%.

---

## Slide 4 — Kiến trúc (2 phút)
**🇯🇵 Tiếng Nhật:**
構造は3層です。左が生データ（人が置く・AIは変更しない）。
中央が AI が編纂したウィキ。459ページが相互リンクで繋がっています。
右の検索は LLM を使わず、ローカルだけで動きます。費用はかかりません。

**🗣️ Romaji:**
Kouzou wa 3-sou desu. Hidari ga nama deeta (hito ga oku・AI wa henkou shinai).
Chuuou ga AI ga hensan shita wiki. 459 peeji ga sougo rinku de tsunagatteimasu.
Migi no kensaku wa LLM o tsukawazu, rookaru dake de ugokimasu. Hiyou wa kakarimasen.

**🇻🇳 Tiếng Việt:**
Cấu trúc hệ thống có 3 tầng. Bên trái là Dữ liệu thô (do con người nhập, AI không được sửa).
Ở giữa là tầng Wiki do AI biên soạn. 459 trang được liên kết chặt chẽ với nhau.
Bên phải là bộ máy Tìm kiếm. Bộ máy này hoàn toàn chạy offline ở Local, không cần gọi LLM nên không tốn chi phí.

---

## Slide 5 — Công nghệ cốt lõi ①: Biên soạn chính xác (Ingest) (2 phút)
**🇯🇵 Tiếng Nhật:**
AI が要約すると、数式や評価値が抜け落ちることがあります。
そこで「抽出→編纂→検証」の2段階にし、抜けた事実は自動で拾い直します。
重複追記も自動で防ぎ、ページの肥大化を抑えます。
壊れたリンクは「エラー帳」が記録し、次回の編纂で自動修正します。
また、質問の複雑さに応じて AI が回答の深さを自動調整します。

**🗣️ Romaji:**
AI ga youyaku suru to, suushiki ya hyoukachi ga nukeochiru koto ga arimasu.
Sokode "chuushutsu→hensan→kenshou" no 2-dankai ni shi, nuketa jijitsu wa jidou de hiroinaoshimasu.
Choufuku tsuiki mo jidou de fusegi, peeji no hidaika o osaemasu.
Kowareta rinku wa "Eraa-chou" ga kiroku shi, jikai no hensan de jidou shuusei shimasu.
Mata, shitsumon no fukuzatsusa ni oujite AI ga kaitou no fukasa o jidou chousetsu shimasu.

**🇻🇳 Tiếng Việt:**
Nhược điểm của AI là khi tóm tắt rất hay bỏ quên các con số và công thức.
Vì vậy chúng tôi áp dụng 2 bước "Trích xuất → Biên soạn → Kiểm chứng", những fact bị rớt sẽ được tự động nhặt lại.
Cơ chế ghi đè thông minh giúp chống phình to trang Wiki.
Những link bị hỏng sẽ được ghi vào "Sổ tay lỗi" để AI tự sửa chữa cho lần sau.
Đặc biệt, hệ thống sẽ tự động điều chỉnh chiều sâu của câu trả lời dựa theo độ phức tạp của câu hỏi.

---

## Slide 6 — Công nghệ cốt lõi ②: Quản lý và Truy vấn (MCP) (2 phút)
**🇯🇵 Tiếng Nhật:**
情報の更新も安全に行われます。「追記」と「上書き」を区別し、矛盾があれば警告を出します。
夜間には AI が「夢」を見て、関連する知識を自動で繋ぎ合わせます。
検索時、特に複数のページからの情報統合（マルチホップ検索）が必要な複雑な質問に対して、AI は一度検索して終わるのではなく、自動で計画を立て、ページ間を「橋渡し」していきます。ページを読み、最適化アルゴリズム（Bandit Exploration）に基づいて [[リンク]] を辿り、各ページの後に「回答に十分な情報が集まったか？」を自己評価し、不足していれば探索を続けます。これはまさに、人間の研究者が Wikipedia を読み込むのと同じアプローチです。

**🗣️ Romaji:**
Jouhou no koushin mo anzen ni okonawaremasu. "Tsuiki" to "Uwagaki" o kubetsu shi, mujun ga areba keikoku o dashimasu.
Yakan ni wa AI ga "yume" o mite, kanren suru chishiki o jidou de tsunagiawasemasu.
Kensakuji, tokuni fukusuu no peeji kara no jouhou tougou (maruchihoppu kensaku) ga hitsuyou na fukuzatsu na shitsumon ni taishite, AI wa ichido kensaku shite owaru no de wa naku, jidou de keikaku o tate, peejikan o "hashiwashi" shite ikimasu. Peeji o yomi, saitekika arugorizumu (Bandit Exploration) ni motodzuite [[rinku]] o tadori, kaku peeji no ato ni "kaitou ni juubun na jouhou ga atsumatta ka?" o jikohyouka shi, fusoku shite ireba tansaku o tsudzukemasu. Kore wa masani, ningen no kenkyuusha ga Wikipedia o yomikomu no to onaji apuroochi desu.

**🇻🇳 Tiếng Việt:**
Việc cập nhật thông tin cũng được thực hiện cực kỳ an toàn. Hệ thống phân biệt rõ giữa "viết thêm" và "sửa sai", nếu có thông tin mâu thuẫn sẽ đưa ra cảnh báo.
Vào ban đêm, AI sẽ "nằm mơ", tự động tìm và kết nối các kiến thức rời rạc lại với nhau.
Khi tìm kiếm, đặc biệt với các câu hỏi phức tạp (Multi-hop), AI sẽ không chỉ đọc 1 trang. Nó tự động đi "bắc cầu" qua các trang thông qua các [[link]] theo thuật toán Bandit, liên tục tự hỏi xem "thông tin đã đủ chưa?" cho đến khi gom đủ căn cứ để trả lời, giống hệt cách một nhà nghiên cứu con người đang đọc Wikipedia.

---

## Slide 7 — Hiệu suất Đa ngôn ngữ (1.5 phút)
**🇯🇵 Tiếng Nhật:**
検索性能を公開データで測定しました。
日本語（JSQuAD）は hit@1 が 92.5%、recall@5 が 98%。
すべてローカル CPU で動作し、追加費用はありません。

**🗣️ Romaji:**
Kensaku seinou o koukai deeta de sokutei shimashita.
Nihongo (JSQuAD) wa hit@1 ga 92.5%、recall@5 ga 98%.
Subete rookaru CPU de dousa shi, tsuika hiyou wa arimasen.

**🇻🇳 Tiếng Việt:**
Chúng tôi đã đo lường hiệu suất trên các tập dữ liệu công khai.
Đối với Tiếng Nhật (JSQuAD), độ chính xác hit@1 là 92.5%, và recall@5 là 98%.
Mọi thứ đều được chạy offline trên CPU nên không tốn chi phí.

---

## Slide 8 — Bảng giá & Chi phí (1.5 phút)
**🇯🇵 Tiếng Nhật:**
従来のRAGは、質問があるたびに毎回約9,000トークンの生データをLLMに読ませるため、検索コストが爆発的に膨れ上がります。
一方、LLM-Wikiでは、取り込み時に88万トークンをWikiに編纂するのに、初期投資として2.6〜13ドル程度かかります。
しかしその代わり、以降の検索フローは劇的に軽くなります。検索処理はローカルで0円で実行され、LLMは要約済みのWikiページを読むだけです（ページ数に応じて約500〜1500トークン）。結果として、質問ごとのトークン費用を90%以上削減でき、月額のサーバー維持費も完全にゼロになります。

**🗣️ Romaji:**
Juuraigata no RAG wa, shitsumon ga aru tabi ni maikai yaku 9,000 tookun no nama deeta o LLM ni yomaseru tame, kensaku kosuto ga bakuhatsuteki ni fukureagarimasu.
Ippou, LLM-Wiki de wa, torikomiji ni 88-man tookun o Wiki ni hensan suru no ni, shoki toushi to shite 2.6 kara 13 doru teido kakarimasu.
Shikashi sono kawari, ikou no kensaku furoo wa gekitekini karuku narimasu. Kensaku shori wa rookaru de 0-en de jikkou sare, LLM wa youyakuzumi no Wiki peeji o yomu dake desu (peejisuu ni oujite yaku 500〜1500 tookun). Kekka to shite, shitsumon-goto no tookun hiyou o 90% ijou sakugen deki, getsugaku no saabaa ijihi mo kanzen ni zero ni narimasu.

**🇻🇳 Tiếng Việt:**
RAG thông thường không tốn tiền LLM lúc nạp dữ liệu. Nhưng mỗi lần có người hỏi, hệ thống phải nhét khoảng 9.000 token thô vào LLM để đọc lại, khiến chi phí tra cứu nở ra chóng mặt.
LLM-Wiki thì ngược lại. Hệ thống chấp nhận "đầu tư" một khoản tiền khá lớn lúc đầu. Thực tế bắt LLM biên dịch 880.000 token thô thành hệ thống Wiki tiêu tốn từ 2.6 đến 13 USD.
Đổi lại, luồng tra câu hỏi về sau trở nên cực kỳ nhẹ. Bước tìm kiếm chạy bằng thuật toán nội bộ với giá 0 đồng, và LLM chỉ việc đọc lại các trang Wiki ngắn gọn đã được tinh lọc (tốn khoảng 500 - 1500 token tùy số lượng trang). Qua đó, hệ thống tiết kiệm đến hơn 90% chi phí token mỗi lần hỏi, đồng thời không tốn 1 đồng nào duy trì máy chủ hàng tháng.

---

## Slide 9 — Dữ liệu thực tế (2 phút)
**🇯🇵 Tiếng Nhật:**
現在、個人Vaultには459のWikiページがあります。66の生データから体系化され、7倍に増幅しました。
99.3%のページが相互にリンクされ、壊れたリンクはゼロです。
さらに、夜間の自動プロセスが5700件のAIニュースを収集し、519ページのWikiに自動編纂しています。

**🗣️ Romaji:**
Genzai, kojin Vault ni wa 459 no Wiki peeji ga arimasu. 66 no nama deeta kara taikeika sare, 7-bai ni zoufuku shimashita.
99.3% no peeji ga sougo ni rinku sare, kowareta rinku wa zero desu.
Sarani, yakan no jidou purosesu ga 5700-ken no AI nyuusu o shuushuu shi, 519-peeji no Wiki ni jidou hensan shiteimasu.

**🇻🇳 Tiếng Việt:**
Hiện tại, kho Wiki cá nhân đang chứa 459 trang. Kiến thức được hệ thống hóa và phân rã từ 66 bản thảo gốc, tăng gấp 7 lần.
99.3% các trang được liên kết chéo với nhau, không hề có link hỏng.
Ngoài ra, một hệ thống Github Action đang tự động chạy mỗi đêm, thu thập 5700 bản tin AI và tự động biên soạn thành 519 trang Wiki.

---

## Slide 10 — Demo thực tế (5.5 phút)
**🇯🇵 Tiếng Nhật:**
（※ここは無言デモのため、字幕のみで進行します）

**🗣️ Romaji:**
(※ Koko wa mugon demo no tame, jimaku nomi de shinkou shimasu)

**🇻🇳 Tiếng Việt:**
(※ Phần này là demo không lời, chạy bằng phụ đề trên màn hình)

---

## Slide 11 — Giới hạn & Lộ trình (1 phút)
**🇯🇵 Tiếng Nhật:**
現状の課題として、459ページ規模で検索遅延が1秒を超えています。
大規模化にはインデックスのシャーディング（分割）が必要です。また、AIのハルシネーション（幻覚）リスクも完全にゼロではないため、人間の確認は依然として重要です。

**🗣️ Romaji:**
Genjou no kadai to shite, 459-peeji kibo de kensaku chien ga 1-byou o koeteimasu.
Daikiboka ni wa indekkusu no shaadingu (bunkatsu) ga hitsuyou desu. Mata, AI no harushineeshon (genkaku) risuku mo kanzen ni zero de wa nai tame, ningen no kakunin wa izen to shite juuyou desu.

**🇻🇳 Tiếng Việt:**
Độ trễ tìm kiếm hiện tại đối với 459 trang chạy hoàn toàn bằng CPU đang vượt mức 1 giây. Việc mở rộng quy mô (Sharding) sẽ là mục tiêu tiếp theo.
Ngoài ra, rủi ro ảo giác (Hallucination) của AI dù được giảm thiểu nhưng chưa thể đảm bảo 100%, con người vẫn cần phải kiểm chứng cuối cùng.

---

## Slide 12 — Tổng kết (2 phút)
**🇯🇵 Tiếng Nhật:**
まとめとして、第二脳の3つの柱を挙げます。
1つ目は、一度編纂することで精度を3倍（96%）に向上させたこと。
2つ目は、ローカル完結により月額インフラ費を$0にしたこと。
3つ目は、多言語（日・英・越）を横断して真の永続的記憶を実現したことです。

**🗣️ Romaji:**
Matome to shite, daininou no 3-tsu no hashira o agemasu.
1-tsu me wa, ichido hensan suru koto de seido o 3-bai (96%) ni koujou saseta koto.
2-tsu me wa, rookaru kanketsu ni yori getsugaku infurahi o $0 ni shita koto.
3-tsu me wa, tagengo (Nichi・Ei・Etsu) o oudan shite shin no eizokuteki kioku o jitsugen shita koto desu.

**🇻🇳 Tiếng Việt:**
Tóm lại, 3 trụ cột cốt lõi của dự án Second Brain này là:
1. Độ chính xác tăng gấp 3 (Lên 96%) nhờ đổi từ "Tìm mỗi lần" sang "Biên soạn một lần".
2. Vận hành không cần máy chủ (Zero Infra), đưa chi phí hàng tháng về $0.
3. Hỗ trợ nhớ vĩnh viễn và đồng bộ đa ngôn ngữ (Nhật-Anh-Việt).

---

## Slide 13 — Lời Cảm Ơn (Thank You)
**🇯🇵 Tiếng Nhật:**
以上で私の発表を終わります。
最後になりますが、このような貴重なインターンシップの機会をくださったHBAおよびRikkeiの皆様に、心より感謝申し上げます。
また、本プロジェクトを完成させるにあたり、技術面で熱心にご指導・サポートしていただいたメンターや同僚の皆様、本当にありがとうございました。
ご清聴ありがとうございました。それでは、質疑応答に移らせていただきます。

**🗣️ Romaji:**
Ijou de watashi no happyou o owarimasu.
Saigo ni narimasu ga, kono you na kichou na intaanshippu no kikai o kudasatta HBA oyobi Rikkei no minasama ni, kokoro yori kansha moushiagemasu.
Mata, hon purojekuto o kansei saseru ni atari, gijutsumen de nesshin ni goshidou・sapooto shite itadaita mentaa ya douryou no minasama, hontou ni arigatou gozaimashita.
Goseichou arigatou gozaimashita. Sore de wa, shitsugi outou ni utsurasete itadakimasu.

**🇻🇳 Tiếng Việt:**
Bài thuyết trình của em đến đây là kết thúc.
Cuối cùng, em xin gửi lời cảm ơn chân thành nhất đến ban lãnh đạo công ty HBA và công ty Rikkei đã trao cho em cơ hội thực tập vô cùng quý báu này. 
Em cũng xin đặc biệt cảm ơn các anh chị mentor và đồng nghiệp đã luôn tận tình hướng dẫn, hỗ trợ em vượt qua các khó khăn kỹ thuật để hoàn thiện dự án.
Cảm ơn mọi người đã chú ý lắng nghe! Em xin phép được nhận câu hỏi và góp ý từ các anh chị ạ.
