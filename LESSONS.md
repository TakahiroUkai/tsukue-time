# 運用メモ(研究ノートの追加で学んだこと)

研究ノートを追加する前に、この文書を最後まで読む。追加の実行が終わったら(うまくいかなかった回も)、「実行ログ」に1件足して、コミットする。公開ページには、この文書の内容を書かない。`README.md` と `check.py` の検査が優先する。

## 使い方(改善を積み重ねる決まり)

1. 研究を選ぶ前に、「見送った候補」と「取得の注意」を読む。見送った研究は、理由が変わらないかぎり選び直さない。
2. 実行の終わりに、次を書く。
   - 「実行ログ」に1件(日付、結果、使った検索語、つまずいた点)。
   - 見送った研究があれば「見送った候補」に1行(題名、雑誌・年、見送った理由)。
   - 取得で新しくわかったことがあれば「取得の注意」に1行。
3. 同じつまずきが2回以上出たら、その対策を `RULES.md` に移し、ここには `RULES.md` に移したと書く。
4. 古くなったり、直ったりした注意は消す。この文書は100行以内を目安に、短く保つ。
5. 書くのは、その実行で自分が確かめたことだけ。推測は「未確認」と付ける。

## 取得の注意(2026-12-25 更新)

- web-fetch エージェント経由で、Frontiersの一部(fped.2025.1609714)は権限エラー、jpeds.comは client_error で読めなかった(2026-11-03)。
- 本文の取得は、1回で約39,000字までしか返らないことがある(それ以降は要約になる)。要約の数字は使わない。続きは offset を指定して取り直す。PMC(pmc.ncbi.nlm.nih.gov)はこの方法で続きを読めた。JAMA(jamanetwork.com)は、同じ位置で切れて続きを読めなかった。
- JAMA系の論文は、限界の欄などを本文で確かめられないことが多い。選ぶなら、先に続きが読めるか確かめる。読めないときは別の研究にする。
- PubMed(pubmed.ncbi.nlm.nih.gov)は、本文が空で返ることがあった。書誌の確認には使えないことがある。
- PMCは、論文によってボット確認画面(reCAPTCHA)が返ることがあった。その場合は、同じURLを繰り返さず、出版社のページ(DOI)か別の論文にする。
- Frontiers、PMC、Nature(オープンアクセス)は、本文を最後まで読める可能性が高い。先にここから探す。ただし nature.com は直接の取得が失敗したことがある(2026-11-02)。同じ論文のPMC版(pmc.ncbi.nlm.nih.gov)は読めた。
- PMC(PMC2675894, Mindell 2009)は、2026-11-03にもreCAPTCHA画面が返った。PMCの確認画面は再現するので、Frontiersなど出版社の全文ページを先に探す。
- Frontiersは、offset 39,000字付近・78,000字付近で取り直せば、本文の最後(限界・結論)まで読めた(2026-11-03)。
- この実行環境では WebFetch を直接使えず、web-fetch エージェント経由になる。add_repo / claude-artifacts のツールは見つからなかった(未確認:環境の設定)。
- Cambridge Core の core-reader ページ(cambridge.org/core/product/.../core-reader)は、offset 0 のあと offset 117000 で取り直すと、本文の最後(限界・結論)まで逐語で読めた(2026-11-08)。PAR(par.nsf.gov)のURLは、別の論文が返ることがあった。
- ニュース記事や学会抄録の報道は、一次情報ではない。選ばない。
- 研究者の大学サイトにある論文PDF(cmu.edu)は、offset 0 と 39000 で最後まで読めた。doi.org と PubMed は PROVENANCE_REQUIRED、psycnet.apa.org は robots_disallowed で開けなかった(2026-12-04)。
- 著者の研究室サイトの論文PDF(jlnrd.github.io)は、offset 0 と 39000 で本文の最後(限界・結論)まで読めた。doi.org は PROVENANCE_REQUIRED で開けなかった(2026-12-05)。
- 著者の大学サイトの論文PDF(squarespace.com)は、web-fetch の offset 0 では約39,800字で切れて要約になり、offset 39810 で取り直すと最後まで(限界の節まで)逐語で読めた(2026-12-10)。PubMed は本文なしの空ページ、doi.org は PROVENANCE_REQUIRED で、書誌の確認に使えなかった(DOIはPDFの印字で確認)。
- MIT のドメインの機関PDF(mitili.mit.edu)は、web-fetch の offset 0 のあと offset 39837 で最後まで逐語で読めた。SendMessage で同じエージェントに offset を指定して続けると通りやすい(2026-12-25)。

## 見送った候補

| 研究 | 見送った理由 |
|---|---|
| 幼児のかんしゃくの長さと構造(Potegal ら, J Dev Behav Pediatr, 2003) | 全文へのリンクがなく、要旨(UMNの記録ページ)しか読めない。未確認 |
| かんしゃくと不安の予備研究(Mireault & Trahan, ERIC EJ1084951) | 33人の予備研究で、雑誌・年・DOIが本文にない。未検証の質問票 |
| 健康な幼児と抑うつ・行動の問題がある幼児のかんしゃく(Belden ら, J Pediatr, 2007) | 臨床寄りの題材で、対象年齢の記述が食い違う(3〜5歳と3〜6歳)。親の報告のみ |
| 幼児の毎日のねばりの変動(Leonard ら, 論文原稿PDF) | 雑誌・年・DOIが本文にない原稿で、後半(考察・限界)を逐語で読んでいない。ねばりは既存記事と近い |
| 睡眠の不規則さと幼児の認知(Sleep 49巻 補遺, 2026。学会抄録) | 報道記事しか読めず、論文本体を確かめられない |
| 1歳ごろの子の就寝ルーティン介入の予備試験(Frontiers in Sleep, 2026) | 予備試験で、全体では群の差がなかった(教育歴で分けた探索的な分析のみ差) |
| 幼児の就寝前スクリーンオフ試験(JAMA Pediatrics, 2024) | 本文の後半(注意力の結果、限界)を確かめられない。睡眠の結果も一部の比較にとどまる |
| 保護者向けeヘルス介入で運動・食事・睡眠を改善する試験(J Med Internet Res, 2025) | 表と本文の数字に食い違いが複数あり、追跡で脱落が76% |
| 屋外遊びの時間帯と感情の乱れ(Child Care Health Dev, 2025) | 時間帯で結果の向きが逆になり、家庭での活かし方に落とし込みにくい。著者自身が、時間の流れを確かめるデータが足りないと述べている |
| 2歳の画面時間と4歳の発達、屋外遊びの関わり(JAMA Pediatrics, 2023) | 差が小さく、限界の欄を本文で確かめられない。親の不安をあおりやすい |
| 非治療的な遊びと不安・感情の知性のシステマティックレビュー(Frontiers in Psychology, 2025) | 限界の欄が最後まで読めず、研究の質を評価していない。表の対象年齢が採択条件(3〜7歳)と合わない |
| 役割あそびの観察ツール Play Matrix の評価(Frontiers in Psychology, 2025) | 42人の道具の検証で、家庭での活かし方に落とし込めない |
| 幼児の音楽訓練と実行機能のメタ分析(Frontiers in Psychology, 2025) | 表の数字が本文の主張と食い違う(頻度別の結果)。全研究で偏りのリスクが高い |
| 小学校の屋外時間を増やす取り組み(Frontiers in Public Health, 2024) | 教師の報告による記述研究で、子どもの結果がなく、本文と表の数字に食い違いがある |
| 保育施設の屋外あそび介入 PRO-ECO(Scientific Reports, 2025) | 予備試験で、群の差は有意でなく、本文と表の数字に食い違いが複数ある |
| 幼児の就寝ルーティン(Mindell, Sleep 2009) | PMCの確認画面で本文を読めなかった |
| 家族と子どもの食の困りごとの統合レビュー(Frontiers in Pediatrics, 2025) | 対象が1〜14歳で、多くが神経発達症の子。抄録と本文で年齢・数が食い違い、追跡の記述も矛盾。数字は1つだけ |
| 学齢児の睡眠アプリ ABCs of SLEEPING のパイロット試験(Frontiers in Sleep, 2026) | 対象が6〜12歳で幼児ではない。32人のパイロットで、脱落もあり、活動量計の結果に差なし |
| 社会性をテーマにした絵本の読み聞かせと向社会行動(Frontiers in Psychology, 2025) | 60人・p=0.036と小さく、本文と表の数字が複数食い違う(性別・一人っ子の人数、共感得点の内訳の合計、媒介分析の計算)。親が介入と評価の両方に関わる |
| 幼児の画面時間を減らす介入の系統的レビュー(J Prim Care Community Health, 2025) | 8件の質的まとめで画面時間の数字がなく、採択件数の計算が合わない。8件中4件は減少なし |
| 親子で体を動かすことの壁と助けのメタ統合(Frontiers in Public Health, 2025) | 採択4件で、効果を測っていないのに「効果的」と結論。方法の本文に採択16件という矛盾。対象も3〜11歳 |
| 親の知識と親子の会話が就学前のことばを支える試験(Leung & Suskind, Academic Pediatrics, 2024) | 全文PDFを取得できず(権限エラー)、DOI・得点・限界を確かめられない。TMWセンターの要旨ページだけでは書けない |
| ADHDの子の親向けプログラムの実現可能性試験(PLOS ONE, 2025) | 対象が5〜12歳で幼児ではない。解析n=18で、要旨と本文・表の数字が食い違う |
| 香港の親教育プログラム(PLOS ONE, 2025) | 子どもの中心は6〜8歳。非ランダム化で、表の信頼区間と係数が合わない |
| 新しい植物性食品の繰り返し提供(J Pediatrics, 2026) | 全文を取得できなかった(client_error)。未確認 |
| 保護者向けeヘルス介入 JMIR 2025(Peng ら, 70886) | 脱落が約24%(限界の欄は76%と記載)、要旨の信頼区間が推定値を含まない、群ごとの人数の合計が合わない |
| EMERGENT オンライン講座試験(Frontiers in Psychology, 2026, 1819302) | 対象が4〜7歳。本文と表・図の人数(456と697)が食い違い、表のCIとp値も複数合わない。限界の節を読めなかった |
| 就学前のリズムと動きの介入(Behavioral Sciences, 2026) | 直後の測定では差がなく、追跡で40〜60%欠損。表のCIが推定値と合わない |
| 幼児の画面時間介入のメタ分析(Child Care Health Dev, 2026, cch.70280) | Wileyが client_error で全文を取得できなかった |
| 小児科の健診で親に数の遊びを伝える試験(Tomasetto ら, Frontiers in Psychology, 2022) | 子どもの数の力に差なし。親の報告の差も小さく、本文と表の数字が複数食い違う(項目数、分散の割合、人数、年齢)。対照群の4分の1にも助言が届いていた |
| 絵本の読み聞かせの課題と助けの質的レビュー(Frontiers in Psychology, 2025, 1635956) | 対象が18歳未満で幼児に限られず、質的研究9件のまとめ。限界の欄を本文で確かめられず、著者表記も食い違う |
| 対話読みが物語る力に与える効果のメタ分析(Frontiers in Psychology, 2025, 1653511) | 効果量の件数(123と117)、人数(2,886と2,202)、I2、p値が本文と表で食い違う。既存の対話読みの記事と分野も近い |
| 家庭での短い子育て介入の長期追跡(PMC12883591) | PMCの確認画面で読めなかった |
| 就学前の身体リテラシー介入の実現可能性試験(Int J Environ Res Public Health, 2025, ijerph22121861) | 4園の試験で、主要な運動の結果は多くが差なし(静止の動きだけ差)。本文の割合と人数が合わない箇所があり、表を確かめられない |
| 学齢児向けの短い睡眠介入のパイロット(Frontiers in Sleep, 2026, frsle.2026.1731331) | 対象が5〜11歳で幼児ではない。対照群なし。本文と表の数字の食い違いが10か所以上 |
| 親向けデジタル子育て介入のクラスタ試験(PLOS Digital Health, 2026, pdig.0001357) | 1園・21クラスで自己報告のみ。追跡で脱落が約42%(待機群は追跡せず)。対象者の内訳の人数が合わない。要旨の「持続」は群間で確かめられていない |
| 幼児の身体活動と実行機能、睡眠の問題の媒介(Chen ら, Frontiers in Psychology, 2025, fpsyg.2025.1606776) | 横断研究で因果を言えず、対象年齢が本文に書かれていない。対象の約34%が解析から外れ、実行機能も睡眠も親の報告。本文と表の食い違い(p値、相関の方法、共変量の調整の有無)があり、結論が因果に言い過ぎ |
| 親が行う幼児の睡眠問題のテレヘルス試験(Shiels ら, Br J Clin Psychol, 2026, bjc.70001 / PMC13456478) | PMCは確認画面、Wileyは client_error で本文を読めなかった |
| 親向け24時間の動きの介入試験(PMC11385828) | PMCの確認画面で読めなかった |
| 幼児の睡眠の研究(Frontiers in Sleep, frsle.2025.1665671) | 権限(PROVENANCE_REQUIRED)で読めなかった。未確認 |
| 幼児の画面時間を減らすプログラムの無作為化試験(PMC11223730, 2024) | PMCが権限(PROVENANCE_REQUIRED)で読めなかった。未確認 |
| 幼児の運動介入と体力のメタ分析(BMC Public Health, 2025, s12889-025-24156-3) | BMC/Springerがcookieエラーのリダイレクトで読めなかった。未確認 |
| 親子の感情の乱れの瞬間評価(Berkowitz ら, PLOS ONE, 2025, pone.0327179) | 観察研究で、解析は89人(登録635人から)。アプリ設計のための項目選びが主目的で、家庭での活かし方に落とし込みにくい |
| 親の感情表現と子どもの語りの系統的レビュー(Frontiers in Psychology, 2025, fpsyg.2025.1629744) | 対象年齢の定義がなく、本文の主要6件の一部が幼児でない。限界の節がなく、表と本文で国・年が食い違い、結論が因果に言い過ぎ |
| 学校での負傷予防の集団無作為化試験(Frontiers in Public Health, 2026, fpubh.2026.1733074) | 対象が6〜17歳で幼児ではない。主要結果の信頼区間が推定値を含まない |
| 幼児の画面時間・座位・身体活動と睡眠のメタ分析(Janssen ら, Sleep Med Rev, 2020, 101226) | 観察研究が中心(31件中23件が横断研究)で、証拠の質は多くが「とても低い」。幼児の画面時間と睡眠時間のメタ分析は有意でない。本文の説明と表の件数が複数食い違う(身体活動・屋外遊び)。親の不安をあおりやすい題材 |
| 乳幼児の自閉症の可能性が高い子への親媒介の早期介入の系統的レビュー(Frontiers in Psychiatry, 2026, fpsyt.2026.1676968) | 対象が6〜22か月で自閉症の可能性が高い子に限られ、幼児一般ではない。件数・人数・年齢が本文と表で複数食い違い、信頼区間もp値も無い |
| 幼児の睡眠の研究(Frontiers in Sleep, frsle.2025.1662221) | 権限(PROVENANCE_REQUIRED)で読めなかった。未確認 |
| 親へのショートメッセージで家庭の学びを支える英国の無作為化試験(PMC12680085) | PMCが権限(PROVENANCE_REQUIRED)で読めなかった。未確認 |
| 就学前の屋外あそびと小学校までの心の健康の追跡(JCPP, 2026, Dodd ら。Growing Up in Scotland) | 論文本体のURLを取れず(大学の機関リポジトリのPDFは client_error)、報道記事しか読めない。観察研究で、数字・限界を確かめられない |
| 親向けデジタル子育て支援のクラスタ無作為化試験(ペルー、Science Advances) | 機関リポジトリのPDFが [binary data] で返り、本文を読めなかった。未確認 |
| 親の話しかけ(応答性)と幼児の心の問題(Feng ら, Frontiers in Psychology, 2026, fpsyg.2026.1688294) | 横断研究で、親の回答のみ。説明できる分散が1%未満。表1の年齢の平均とp値が合わないなど、本文・要旨・表の食い違いが複数。要旨が効果の違いを言い過ぎ |
| 短く回数を増やした屋外あそびと幼児の身体活動の集団無作為化試験(Driediger ら, IJERPH, 2019, ijerph16214126) | 主要・副次のすべてで群の差なし。要旨と表のp値、脱落率(要旨9%/30%に対し計算上は約25%/36%)、年齢範囲が食い違う |
| 親のストレスと就学前児の社会情緒の力(Yu ら, Frontiers in Psychology, 2025, fpsyg.2025.1679084) | 横断の親回答のみで、本文は「証明した」と因果に言い過ぎ。尺度の範囲(1〜5/1〜7)や表の注記の食い違い。限界の節を本文で読めなかった。親の不安をあおりやすい |
| 就学前の日課と社会情緒(PMC12276931) | PMCの確認画面で読めなかった |
| Frontiers in Psychology 2026, fpsyg.2026.1644623 | PROVENANCE_REQUIREDで読めなかった。未確認 |
| WHO 5歳未満の身体活動・座位・睡眠のガイドライン(2019) | who.int が PROVENANCE_REQUIRED で読めなかった。未確認 |
| 就寝前の読み聞かせで問いかけを足す2週間の試験(Winter ら, PLOS ONE, 2026, pone.0340068) | 対象が6〜8歳で幼児ではない。解析38人で、群の差は主要な項目でほぼ無し(流暢性の交互作用だけ p=.036)。読書なしの対照群が無く、本文内の数字の食い違いが複数(読書頻度の合計100.9%、下位尺度の範囲など) |
| デジタル子育て介入の系統的レビュー(Sandborg ら, J Med Internet Res, 2026, e85525) | 38介入の結果が「混在」で、メタ分析はできず、家庭での活かし方に落とし込めない。要旨と本文で試験の内訳の件数が合わない |
| 親向け24時間の動きの介入試験(Feng ら, IJBNPA, 2024, s12966-024-01650-2。香港・147組) | 全文は機関リポジトリのPDFを offset 39000 で最後まで読めたが、主要な結果は終了直後に差なしで、24週後の1つの比較だけ p=0.046(per-protocol では有意でない)。表と本文の食い違い(全群でASIが低下しているのに「統合群だけ」と記述など)が複数。園単位のクラスタを解析で考慮していない |
| INSIGHT 応答的な子育て介入と自己調整(PubMed 39325391, 2024) | PubMedが本文なしの空ページで返り、書誌・結果を確かめられなかった。未確認 |
| 感情調整と親の温かさの縦断研究(Isdahl-Troye ら, Scientific Reports, 2025, s41598-025-06846-5) | 観察研究で親回答のみ。追跡で脱落48%(4回目)。対象が3〜10歳に及ぶ。適合度のχ2(35)=22.0とP=.04が合わない、検定の自由度が人数より大きいなど食い違い。表を本文で確かめられず、温かさと行動の問題の関連は小さい |
| 就学前の睡眠時間と後の行動・認知の個人データメタ分析(PMC10805899, 2024) | PMCが権限(PROVENANCE_REQUIRED)で読めなかった。未確認 |
| 感覚に基づく介入の系統的レビュー(Piller ら, Frontiers in Pediatrics, 2025, fped.2025.1720179) | 対象が0〜21歳の感覚処理の困りごとがある子で、幼児一般ではない。医療・療育寄りで、結果の数字も表にない(補足ファイル) |
| 5〜6歳の集団音楽ゲームと協力行動の試験(Yang ら, Frontiers in Psychology, 2026, fpsyg.2026.1763858) | 60人・1園で、対照群は活動なし。効果量が本文内で食い違い(0.177と0.25)、割合(81.3%など)が人数30に合わない。要旨の「安定」と本文が合わない。園での活動で家庭に落とし込みにくい |
| 園の先生の「気持ちに寄りそう」足場かけと絵本の場面での幼児の関わり(Wu & Song, Frontiers in Psychology, 2026, fpsyg.2026.1743106) | 2クラス(先生1人ずつ)の準実験で、解析41人・1回10分以内。先生の違いと条件を分けられず、先生の評価は介入した本人。「生理的な覚醒」と書くが自己評価。園での活動で家庭に落とし込みにくい |
| 家庭での絵本の読み聞かせと発達のシステマティックレビュー(Galea ら, Frontiers in Language Sciences, 2025, flang.2025.1540562) | 全文は offset 39000 で最後まで読めたが、総人数(24,358と24,859)、検索の流れの件数、質の割合、ほか多数が本文・要旨・表で食い違う。I2などが示されず。既存の絵本の記事と分野も近い |
| 甘さ控えめのおやつと保護者教育の試験(Mennella ら, Am J Clin Nutr, 2026, 101272) | ScienceDirect は要旨と導入の一部しか読めず、PMCは2027年まで公開されない。脱落・限界・結果の本文を確かめられない。70組で、塩味の好みが上がる副次的な結果もある。未確認 |
| 家庭での算数遊びの予備試験(Deleş & Aral, Frontiers in Psychology, 2026, fpsyg.2026.1903843) | 本文は最後まで読めたが、20人(各群10人)の予備試験で、盲検なし、多重比較の補正なし、同じ園からの両群で混ざる可能性。方法と考察で園の種類の記述が食い違う |
| 非応答的な食事の与え方と子の食行動のメタ分析(Wang ら, Nutrients, 2022, 14(9):1896。PMC9103127) | 全文は offset 0・39000・78000 で最後まで読めたが、94件中有意は19件で結果がまちまち。合算は2〜3件ずつで、効果量が小さい(β=0.04〜0.09)。研究数(10と9)、自発的参加の数(9と6)、満腹反応の向きが本文内で食い違い、標本の重複の可能性。2022年で最新でもない |
| 3歳のほめ言葉と7歳ごろまでの行動(McDermott ら, Developmental Science, 2024, desc.13531) | Wileyが client_error で全文を取得できず(DOI経由も同じ)。ニュース記事だけでは書けない。60人の小規模。未確認 |
| 幼児の親向けオンライン性教育の集団無作為化試験(Chen ら, Frontiers in Public Health, 2026, fpubh.2026.1817229) | 対象は幼稚園4園の保護者217人で、結果は親の知識・態度・行動の得点のみ(子どもの結果なし)。ふだんの子育てに落とし込みにくい |
| 親が進める幼児の実行機能の介入の系統的レビュー(O'Reilly ら, Developmental Review, 2025, 10.1016/j.dr.2025.101198) | 全文を読めず(ORAのPDFは別の論文だった)、要旨だけ。8件・1,815人のメタ分析で、全体の差は有意でなく、追跡の2件だけ差あり。限界・heterogeneityを確かめられない |
| 幼児の基本的な運動の介入と実行機能・社会情緒のメタ分析(Li ら, Frontiers in Psychology, 2025, fpsyg.2025.1721589) | 本文は最初の約31%しか逐語で読めず、後半は要約。要旨・結果・考察で数字が食い違う(信頼区間、頻度の定義、効果量、I2が68%と33.5%)。10件で社会情緒の効果は小さい |
| 就学前の運動と栄養の園での介入と肥満のシステマティックレビュー(Rico-González ら, J Nutr Metab, 2026, jnme/9563746。PMC12824873) | 12件すべてが偏りのリスク高。結果は7件で減少・5件で差なしとまちまちで、肥満の予防・減量に寄る医療寄りの題材。園での介入で家庭に落とし込みにくい。本文は約40,000字までしか逐語で読めず(全164,284字) |
| 幼児の全般的発達遅滞の園での発見と介入(Zhang ら, Frontiers in Public Health, 2026, fpubh.2026.1860897) | 非ランダム化で、介入群15人・対照群15人(保護者の希望で割り付け、検出力0.65)。診断・療育の題材で、結果の節が約40,000字以降で読めなかった |
| SPIRE幸福モデルのビデオフィードバック介入(Yang ら, Frontiers in Psychology, 2026, fpsyg.2026.1915668) | 27人のパイロット試験。主要な結果の数字・限界の節が約40,000字以降で読めなかった |
| 親向けの画面時間介入と発達のメタ分析(IJBNPA, 2026, s12966-026-01919-8) | Springerが client_error で読めなかった。未確認 |
| Healthy Start 介入と心理的ストレス・睡眠(Olsen ら, PLOS ONE, 2022, pone.0264514) | 543人の無作為化だが、睡眠・ストレスの主要結果はすべて差なし。2022年で最新でもない。後半は逐語で読めていない |
| 保育施設の栄養・身体活動の環境介入 NAP SACC UK(Kipping ら, Lancet Reg Health Eur, 2025, 101550) | 52施設・835人(2〜5歳)の集団無作為化試験だが、主要結果(園での摂取エネルギー・身体活動)は差なし。読めたのは大学の報道ページのみで、数字・限界を本文で確かめられない |
| 対話読みと物語る力の系統的レビュー(Özcan, Frontiers in Education, 2026, feduc.2026.1817388) | 既存の記事(2026-11-02-dialogic-reading)と同じ研究。本文は約22%しか逐語で読めず、年齢(3〜5歳と3〜6歳)や件数が食い違う |
| 幼児の音楽訓練と実行機能のメタ分析(Lu ら, Frontiers in Psychology, 2025, fpsyg.2024.1522962) | 見送り済みの研究の再出現。本文は約27%しか逐語で読めず、限界は要約のみ |
| 小児科での子育て介入 PriCARE の対面・オンライン比較(Andom ら, Frontiers in Pediatrics, 2026, fped.2026.1709280) | 本文は offset 0・39000・78000 で最後まで読めたが、考察と表で数字が食い違う(-7.45と-7.81、-3.80と-3.84)。対面は過去の試験との比較で、同時の対照ではない。年齢の下限が評価尺度の対象(2歳〜)と合わない。行動の問題を測る題材で、医療寄り。主要結果は親の回答のみ |
| 親の養育スキルと実行機能の予備研究(Hendrawan ら, Child Neuropsychology, 2026, 10.1080/09297049.2025.2612025) | 2つの予備研究で、全文を取得できず(大学の記録ページは要旨のみ)、年齢・人数を確かめられない。未確認 |
| 幼児の身ぶり・指さしと意図の分析(Karadağ ら, Infancy, 2026, infa.70072) | 本文は最後まで読めたが、既存動画の二次分析・横断で47人(13・18・23か月)。年齢差は補正後ほぼ有意でなく、人数の内訳や平均の数字が本文内で食い違い、家庭での活かし方に落とし込みにくい |
| 空間の力を伸ばす園の介入(Lewis Presser ら, Education Sciences, 2025, educsci15060727) | 本文は最後まで読めたが、割り付け方法が不明の準実験で、年齢が未記載。教室数・教師数・検定の数字が本文内で複数食い違い、結論が結果より強い |
| 中国の幼稚園家庭向けデジタル子育て介入の家族の人数別・二次解析(Fang ら, J Med Internet Res, 2026, e101388) | 先行試験の二次解析で、家族の人数で分けた層ごとの結果。人数別の差の検定は有意でなく、層ごとに有意が出る箇所がまちまち。限界の第1〜3項を逐語で読めず(約39,953〜79,953字と約119,906〜139,953字が要約)。家庭に落とし込みにくい |
| 長めの家族の食事と子どもの野菜・果物の摂取の無作為化試験(JAMA Pediatrics, 2023, PMC10071335) | PMCが PROVENANCE_REQUIRED で読めなかった(リダイレクト後のURL)。未確認 |
| 家庭ベースの短い子育て介入の長期追跡(PMC12883591)ほか UCL版 Dhar ら 2026 PDF | PMC12883591 は見送り済み。UCL Discovery の PDF は client_error。未確認 |
| 親の発達を促す関わりと就学前児の心の健康(Li ら, Frontiers in Public Health, 2026, fpubh.2026.1677781) | 横断研究(21,366人)で因果を言えず、オッズ比も1に近い(0.98・1.04)。本文は約39,900字までしか逐語で読めず、方法の途中で切れた |
| 親向けの応急手当プログラムの待機群比較試験(PubMed 42191408) | PubMedが client_error で読めなかった。未確認 |
| 就学前の8週間の運動介入と認知・情緒・運動(Chiu ら, Children, 2026, children13030319) | 準実験で解析33人(介入19・対照14)。本文は約39,900字しか逐語で読めず、結果と限界は要約。情緒尺度の出典にも疑問 |
| 遊びを取り入れた運動介入のクラスター無作為化試験(Agnese ら, Front Sports Act Living, 2026, fspor.2026.1917249) | 本文は最後まで読めたが、8クラス・解析139人で、評価者は非盲検、対照群の脱落24.2%(介入群6.1%)、事後登録。園での週2回60分の運動で家庭に落とし込みにくく、表と本文の照合もしていない |
| 親のスマホ利用(phubbing)と子の社会情緒のメタ分析(Zhang ら, Psychol Res Behav Manag, 2023, PMC10591670) | 全文は最後まで読めたが、対象は中国の子ども56,275人で平均年齢約13歳。幼児ではなく、ほとんどが横断研究 |
| 親のスマホ利用と子どもの問題的なメディア利用のメタ分析(Zhang ら, J Med Internet Res, 2025, PMC11799820) | 全文は読めたが、対象の平均年齢は約13.8歳で幼児ではない。信頼区間が推定値を含まない誤記もある |
| 幼児のADHDリスクに対する親向けトレーニングの無作為化試験(Fuengfoo ら, Translational Pediatrics, 2026, 10.21037/tp-2025-1-898) | 診断・療育寄りの題材で、48人(各群24人)。本文は約39,900字(全69,762字)までしか逐語で読めず、限界は要約のみ。時間×群の交互作用は有意でなく、親の肯定的な関わりの数字が要約内で食い違う |
| 2~5歳の野菜の摂取を増やす方法の系統的レビュー・メタ分析(Nekitsing ら, Appetite, 2018, 10.1016/j.appet.2018.04.019) | 本文は最後まで読めたが、デザインの件数(3件と13件)、サンプルの最大人数、戦略の結論(味の繰り返し単独か報酬との組み合わせか)など食い違いが10か所以上。多くの研究が質が弱〜中。2018年で最新でもない |
| 乳幼児の食べ物への繰り返し接触のレビュー(Spill ら, Am J Clin Nutr, 2019, PubMed 30982874) | PubMedが client_error、OUPが PROVENANCE_REQUIRED で本文を読めなかった。未確認 |
| 昼寝とおぼえる力のメタ分析(Souabni ら, Sleep Medicine, 2025, 10.1016/j.sleep.2025.106649) | 本文は最後まで読めたが、件数(27と31)、調整変数の結果の記述、引用番号が本文内で食い違う。1回の昼寝の実験が中心で家庭に落とし込みにくく、3歳以上の群は出版バイアスの疑い |
| 外あそびと24時間の動きのシステマティックレビュー(James ら, J Sport Health Sci, 2025, 10.1016/j.jshs.2025.101115) | 本文は最後まで読めたが、対象が1.6〜15.5歳で幼児に限られず、横断研究が中心で確かさは低〜とても低。本文・表・要旨の食い違いが17か所 |
| 数字すごろくの総説(Siegler, Child Development Perspectives, 2009) | 新しい実験ではなく、限界の記述がなく、数字の多くが図だけ |
| 幼児のボードゲームと数学的推論(Koç ら, Frontiers in Psychology, 2026, fpsyg.2026.1862028) | 24人の予備的な準実験で、本文の統計に食い違いが多い |
| "Helping" と "Being a helper" の声かけの実験(Bryan ら, Child Development, 2014) | 全文は読めたが、要旨と本文で比較条件・年齢の記述が食い違い、名詞の言い方の効果に否定的なメタ分析(Witkowska ら, 2024。要約の題名のみ、未確認)もある |
| 親が家で野菜を14日間あじみさせる無作為化試験(Fildes ら, J Acad Nutr Diet, 2014) | 全文は読めたが、脱落が大きい(割り付け1,006家庭のうち分析221家庭) |
| 「スープを全部飲んで」と促すと食べる量はどうなるか(Galloway ら, Appetite, 2006, PMC2604806) | 全文は読めたが、人数の記述(27人と29人)、BMIとの相関の向き、要旨と検定結果が食い違う |
| 「なりきり」で幼児のねばりが変わる実験(White ら, Child Development, 2017) | 大学リポジトリのPDFが PROVENANCE_REQUIRED で、要旨しか読めなかった。未確認 |
| 4歳ごろの合奏・歌と助け合い(Kirschner & Tomasello, Evol Hum Behav, 2010) | eva.mpg.de の全文は読めたが、主な結果の割合が図のみ、割り付けの説明が食い違い、再現しなかった追試(Baier ら, 2021)がある |
| 幼児の食べ物の絵本と野菜(Heath ら, Frontiers in Psychology, 2014, fpsyg.2014.00191。"Let's look at leeks!") | 本文は最後まで読めたが、味見の主要な結果は有意でない(p=0.07)。年齢・人数・自由度・カイ二乗とp値の食い違いが10か所以上。対照群(本を見ない子)がなく、研究者は非盲検 |
| 幼児の野菜の繰り返し提示(保育園, J Acad Nutr Diet 2012, O'Connell ら) | 介入園で食べた量が減り仮説と逆。園単位の割り付けで、表のモデルと本文の説明が合わず、人数も94人と71人で食い違う |
| 親が行う野菜の食べ慣れ試験(J Acad Nutr Diet 2014, Fildes ら) | 表の数字が合わない(嫌いの人数11と割合48%)。回収率が約2割で、開始時の群の差もある |
| 家庭での嫌いな野菜の食べ慣れ・5群比較(Holley ら) | 全体の群の差は有意でなく、対照との比較だけ差。片側検定らしく、表と本文の数字が複数食い違う。書誌が本文に無い |
| 母と1歳半の子のスマホ使用中のやりとり(Frontiers in Psychology 2021, Konrad ら) | 54組で設計は良いが、「再開後の差」の統計値が食い違う(F=0.1でp=.38)ほか、事後比較の符号や因子分析の記述に矛盾 |
| 指さしと実行機能・数の発達(Eur J Psychol Educ 2025, Taruscia ら) | 4〜6歳の相関研究で、本文と表で相関の数字が違い、家庭でできる介入ではない |
| 背景テレビと幼児の遊び(Schmidt ら, Child Development, 2008) | 本文PDF(typeset.io→scispace.com)が PROVENANCE_REQUIRED で読めなかった。未確認 |
| 背景テレビと実行機能の調査(PMC8753321) | 横断の電話調査で親の回答のみ。本文と表の数字・符号が複数食い違う |
| 画面を切り上げるときの研究 "Screen Time Tantrums"(Hiniker ら, CHI 2016) | 研究室のページは要旨だけで、本文PDFを取得できなかった。未確認 |
| 幼児の身ぶり(指さし)と後の語彙(Rowe ら, First Language 2008, PMC2745165) | 全文取得が39,894字で切れ、後半が要約。回帰表の人数が「352」と本文の53と食い違う |
| 身ぶりと後の語彙・文の複雑さ(PMC2677374。書誌情報が本文になく未確認) | 表の有意水準の印と本文が食い違い、構文の表の数値も不整合 |
| 昼寝を抜いた幼児の感情反応(Berger ら, J Sleep Res, 2011, PMC3258474)/ 昼寝と自己調整(Miller ら, 2015, PMC4430484) | 解析が10人・12人の小さな実験。睡眠は既存記事(昼寝と記憶)と分野も近い |
| 絵本の名づけと幼児の学び(Khu ら, Front Psychol, 2014, PMC3933771)ほか絵本・ことば4件 | 18か月児で効果なし、年齢間の検定が要約でしか読めず。ことば・絵本は既存記事と近い |
| 親が選択肢を出すことと幼児の実行機能(Castelo ら, Frontiers in Psychology, 2022, fpsyg.2021.773492。PMC8802749) | 全文は offset 0・39894 で最後まで読めたが、4つの標本を合わせた横断の相関研究(366人)。親の人数が合わない(182+178=360)、低所得の2標本では選択肢の結果が成り立たない、本文が「どの標本でも」と言い過ぎ。著者に測定会社の株式保有あり |
| ごっこ遊びゲームと感情のコントロール(Goldstein & Lerner, Developmental Science, 2018, desc.12603) | 全文は最後まで読めたが、教室の人数の合計が97と合わない、効果量なし、多重比較の補正なし、7つの結果のうち有意は2つ、要旨・本文・表の食い違いが10か所。介入は研究者が園で実施し、家庭に落とし込みにくい |
| 親子で遊ぶ実行機能ゲーム "No Touch Pig"(Sobel ら, IDC 2019, 10.1145/3311927.3323132) | 学会論文で37組。主な結果は p=0.049 の「ぎりぎり有意」で、報告の統計値からは解析人数が33人ほどに見え、要旨と本文の書き方が食い違う。商品のゲームの評価 |
| 幼児の手伝いに親の励ましは影響するか(Warneken & Tomasello, Infancy, 2013) | 差なしの結果(帰無仮説の受容)が結論の1つ。本文の人数が合わない(未達成11人と内訳9人)、自由度の食い違い、脱落が多い(実験1は最終36人に対し除外23人)。既存の「お手伝いとごほうび」記事とも近い |
| 虐待のあった家庭の親への思い出話トレーニング(Valentino ら, Child Abuse Negl, 2013, PMC3740088) | 44組の予備試験(待機群比較)で、対象が虐待の認定を受けた家庭。主要な「くわしく話す」の差は p=.08。本文は約41%しか逐語で読めなかった |
| 親が理由を添えると幼児の従う行動が増えるか(Wilder ら, J Appl Behav Anal, 2010, PMC2998253) | 単一事例の実験で6人(3〜4歳)。治療の結果の数字が図だけで本文にない。考察は約39,900字以降で逐語で読めず |
| 古典的な道徳の物語と正直さ(Lee ら, Psychological Science, 2014) | SAGEが有料で本文を読めず、要旨しか確かめられない |
| 18か月の社会経済的な背景による処理速度とことばの差(Fernald ら, Developmental Science, 2013, PMC3582035) | 本文は最後まで読めたが、48人で調査地と家庭の層がほぼ重なり(交絡)、限界の節がなく、F=8.6に対するp<.001など統計の記述が食い違う。ことばは既存記事と近く、親の不安をあおりやすい |

## 実行ログ

- 2026-11-02: 追加なし(見送り)。上の6件を確認したが、基準を満たす研究がなかった。食事の研究1件はPMCの確認画面で読めなかった。次回は、食事・運動・園生活の分野で、Frontiers、PMC、Natureの全文が読める論文から探す。
- 2026-11-02(2回目): 追加なし(見送り)。検索語は preschool randomized trial、pretend play / music、vegetables / feeding、outdoor play。全文が読めた5件を確認したが、限界の欄が読めない、表と本文の数字の食い違い、群の差なし、家庭に落とし込めない、のいずれかで基準を満たさなかった。次回は、食事(ベジタブルの繰り返し提供など)や睡眠で、結果が明確な無作為化試験かレビューを、PMC・Frontiersから探す。
- 2026-11-03(2回目): 追加なし(見送り)。検索語は repeated exposure vegetables toddlers、preschool bedtime routine RCT、Frontiers preschool parents RCT。全文を最後まで読めた2件(上の食の統合レビューと学齢児睡眠アプリ)は基準外。Mindell 2009はPMC確認画面で読めず。次回は、Scientific Reports・BMC・PLOS ONE など出版社の全文ページから、幼児を対象にした無作為化試験かレビューを探す。
- 2026-11-03(3回目): 追加なし(見送り)。検索語は responsive feeding preschool、shared book reading RCT、systematic review preschool screen / physical activity。全文を読めた3件(上の絵本・画面時間レビュー・親子運動メタ統合)は、本文と表の食い違いや数字の不足で基準外。Frontiers in Pediatrics(fped.2025.1609714)は権限エラーで読めず、J Pediatricsは取得エラー。次回は、Frontiers・PMCで、人数が数百人以上で結果の数字が表と合う無作為化試験を探す。
- 2026-11-04: 追加なし(見送り)。検索語は parenting tantrums RCT、toddler language conversational turns、PLOS ONE/Sci Rep 2-5 years。上の3件を確認したが基準外。この実行でも add_repo / claude-artifacts のツールは見つからず、非公開Artifactは更新できなかった(未確認:環境の設定)。次回は、先に全文が読める論文の候補を3件以上並べてから、幼児(1〜6歳)の対象かを確かめる。
- 2026-11-05: 追加あり(PLOS Medicine 2021, Jeong ら。3歳までの親向けプログラムのメタ分析)。検索語は preschool RCT Frontiers、toddlers systematic review、parenting interventions meta-analysis。候補4件は上の表のとおり見送り。PLOS Medicine(journals.plos.org)は web-fetch で offset 39000・78000 まで本文が読め、要旨と本文の数字も一致したので、PLOS系を先に探すとよい(未確認:ほかのPLOS論文も同様か)。この実行でも add_repo / claude-artifacts のツールは見つからなかったが、Artifactツールは使えるか確かめる。
- 2026-11-05(2回目): 追加なし(見送り)。同日に1件追加済み。検索語は number talk preschool、mindfulness parenting stress、preschool RCT toddlers sleep/play/feeding。Frontiers(fpsyg.2022.1051822)は offset 39000・78000 で最後の節まで読めたが基準外。Mindell 2026(frsle.2025.1722530)は見送り済みと同じ研究で、全体に差なしのため選ばず。PLOS ONE(pone.0339009)は RATE_LIMIT_EXCEEDED で読めず(未確認)。次回は、同じ研究を再確認しないよう、見送り表を先に検索結果と照らす。
- 2026-11-06: 追加なし(見送り)。検索語は randomized trial toddlers preschool PLOS ONE/BMC/Sci Rep、systematic review preschool shared reading/sleep/outdoor、PLOS parenting cluster trial。全文を読めた2件(上の表)は基準外。PMC12883591はreCAPTCHA、PubMed(41941109)は本文が空、PLOS ONE(0323483・0323959・0330597)は RATE_LIMIT_EXCEEDED で読めず(未確認:題材と年齢。並列で取ったことが原因かは未確認)。次回はPLOSを1件ずつ間隔をあけて取る。この実行でも add_repo / claude-artifacts のツールは見つからず、非公開Artifactは更新していない。
- 2026-11-06(2回目): 追加なし(見送り)。検索語は preschool physical activity RCT、picky eating meta-analysis、preschool sleep cohort、PLOS 2-5 years parenting。全文を読めた3件(上の表)は基準外。PMC8431657はreCAPTCHA、Frontiers in Public Health(fpubh.2025.1592098)は権限(PROVENANCE_REQUIRED)で読めず、PubMed(40538170)は client_error(いずれも未確認)。web-fetch エージェントはPLOS・Frontiers(Sleep)・MDPIで本文を最後近くまで読めた。この実行でも add_repo / claude-artifacts のツールは見つからず、非公開Artifactは更新していない。次回は、幼児(1〜6歳)で、無作為化の大規模試験かメタ分析を、PLOS・MDPI・Frontiersから、候補を並べてから探す。
- 2026-11-07: 追加なし(見送り)。検索語は preschool RCT sleep/nap/physical activity、toddler vegetable responsive feeding、screen time language meta-analysis、outdoor/free play executive function、Sci Rep/BMC/PLOS 2-5 years。全文を最後まで読めたのは Chen 2025 の1件のみで基準外。PMC(2件)・Wiley・Frontiers in Sleep は読めず。Frontiersの心理学は offset 0・39000・78000 で最後まで読めた。この実行でも add_repo / claude-artifacts のツールは見つからず、非公開Artifactは更新していない。次回は、検索結果に出た時点で題名・年齢・デザインを見て、幼児が対象のRCT/メタ分析に絞ってから本文を取る。
- 2026-11-07(2回目): 追加なし(見送り)。検索語は PLOS ONE RCT toddlers 2-5 years、preschool meta-analysis sleep/picky eating/physical activity。候補は上の3件で、PMC・BMCは読めず、PLOSの1件は観察研究で小規模。PLOS ONE(pone.0338422)は RATE_LIMIT_EXCEEDED(未確認)。web-fetchは並列にせず、1件ずつ取るとPLOSは読めた。この実行でも add_repo / claude-artifacts のツールは見つからず、Artifactは更新していない。次回は、PLOS・Frontiersの全文ページで、幼児対象のRCT/メタ分析を先に3件並べてから取る。
- 2026-11-08: 追加あり(Journal of Child Language 2026, Coffey & Snedeker。保護者の話しかけとことばの関連のメタ分析)。検索語は preschool RCT emotion regulation、caregiver speech language meta-analysis など。候補3件のうち上の2件は見送り。web-fetch を1件ずつ、本文の後半は offset を指定して取り直すと、限界と結論まで逐語で読めた。この実行でも add_repo / claude-artifacts のツールは見つからなかったが、Artifactツールで更新できた(index.html は保存済みの版から外側の枠を除いて再公開し、files で research.html・share.html だけ差し替え。公開ページの取得は PROVENANCE_REQUIRED で確かめられなかった)。
- 2026-11-09: 追加なし(見送り)。検索語は preschool RCT sleep/play/feeding、meta-analysis sleep/screen/physical activity、picky eating、cluster RCT preschool emotion/language、shared book/pretend play meta-analysis。全文を読めたのは Janssen 2020(UCLの機関リポジトリのPDF)の1件で基準外。このPDFは offset 0 のあと offset 39000 で取り直すと最後まで逐語で読めた。ほかの候補(学校単位の情動教育試験、ごっこ遊びのメタ分析、共有読書のメタ分析)は、家庭に落とし込みにくい、既存の記事と分野が近い、全文が未取得のため選ばず(未確認)。この実行では claude-artifacts のツールは見つからず、Artifactも更新していない。次回は、画面時間・睡眠の観察研究を避け、食事・遊び・園生活の無作為化試験を探す。
- 2026-11-10: 追加なし(見送り)。検索語は preschool RCT parents Frontiers/PLOS、responsive feeding meta-analysis、preschool sleep RCT、systematic review reading/play/bedtime。全文を読めたのは Frontiers in Psychiatry のレビュー1件のみで基準外。Frontiers(Sleep)とPMCは PROVENANCE_REQUIRED で読めず(未確認)。この実行では web-fetch エージェントが、許可の確認に答えがない URL を再試行できず、同じ失敗が続いた。claude-artifacts のツールは見つからず、Artifactは更新していない。次回は、PLOS・Nature など別の出版社の全文から、幼児一般が対象のRCT/メタ分析を探す。
- 2026-11-11: 追加なし(見送り)。検索語は Scientific Reports/PLOS ONE/Frontiers の preschool RCT、outdoor play cohort、digital parenting Peru。上の3件を確認したが、2件は本文を読めず(機関リポジトリのPDFは client_error と [binary data])、Frontiersの1件は本文・表の食い違いと横断研究で基準外。機関リポジトリのPDFは取れないことが多い(2回確認)ので、出版社の全文HTML(Frontiers・PLOS)を先に探す。この実行では claude-artifacts と add_repo のツールは見つからず、Artifactは更新していない(追加が無いため)。
- 2026-11-12: 追加なし(見送り)。検索語は preschool RCT PLOS/Sci Rep/Frontiers、picky eating responsive feeding、parenting stress、routines。全文を読めた2件(上の屋外あそび・親のストレス)は基準外。PMC・Frontiers・who.int は読めず(PMCは確認画面、他は PROVENANCE_REQUIRED。未確認)。PMC6861919(IJERPH)は web-fetch の offset 0・39000・78000 で最後まで読めた。リポジトリは既にあり git pull --ff-only origin main で最新(HEADはdetachedだったので main に切替)。この実行では claude-artifacts のツールは使わず、追加が無いのでArtifactも更新していない。次回は、PLOS・MDPIなど全文が読める出版社から、結果に差があり数字が表と合う幼児対象の無作為化試験かメタ分析を、候補を先に3件並べて探す。
- 2026-11-13: 追加なし(見送り)。検索語は preschool RCT PLOS ONE/Sci Rep、meta-analysis sleep/picky eating/free play、bedtime reading language。全文を最後まで読めた3件(JMIR 2026のレビュー、Frontiers 2025の絵本と向社会行動=既に見送り済みの研究、PLOS ONE 2026の就寝前読み聞かせ)は基準外。PLOS ONEは並列に取ると RATE_LIMIT_EXCEEDED、通常の記事ページ(article?id=)を1件ずつ取ると offset 39916・78000 で最後まで読めた(printable の file URL は不可)。この実行では add_repo と claude-artifacts のツールは見つからず、追加が無いのでArtifactも更新していない。次回は、対象が3〜5歳で、群の差が主要な結果にある無作為化試験を、検索結果の段階で年齢を確かめてから取る。
- 2026-11-14: 追加なし(見送り)。検索語は preschool RCT parents PLOS ONE/Sci Rep、picky eating responsive feeding、free play meta-analysis、24-hour movement parent intervention。全文を最後まで読めたのは Feng 2024(機関リポジトリのPDF、offset 0 と 39000 で逐語で読めた)の1件で基準外。INSIGHT試験はPubMedが空ページで未確認。PLOS ONE・MDPIの候補は検索結果の段階で幼児一般でない、または観察研究。リポジトリは既にあり main に切替えて git pull --ff-only origin main で最新。この実行では add_repo と claude-artifacts のツールは見つからず、追加が無いのでArtifactは更新していない。次回は、PubMed以外(出版社HTML・PLOS・Frontiers)で、幼児一般のRCT/メタ分析を、検索結果の段階で題名・年齢・結果の差を確かめてから取る。
- 2026-11-16: 追加なし(見送り)。検索語は toddler vegetable repeated exposure RCT、preschool pretend play meta-analysis、preschool sleep meta-analysis、parent praise RCT、emotion regulation parent intervention。候補は上の2件と、見送り済みの Frontiers 1475387(非治療的な遊びのレビュー)の再出現。Nature(Sci Rep)は offset 0・39000・78000 で本文を読めたが、表は読めず基準外。この実行では add_repo と claude-artifacts のツールは見つからず、追加が無いのでArtifactは更新していない。次回は、見送り表と検索結果を先に照らし、幼児一般のRCTで、PLOS・Frontiers の全文が読めるものを探す。
- 2026-11-16(2回目): 追加なし(見送り)。検索語は RCT preschool 3-5 parents PLOS ONE、toddlers meta-analysis sleep/feeding/play、preschool nature/music/cooking RCT。全文を最後まで読めた2件(上の表)は基準外。web-fetch は PDF(public-pages-files-2025.frontiersin.org の /pdf URL)を offset 0・39879 で最後まで読めた。この実行でも add_repo と claude-artifacts のツールは見つからず、追加が無いのでArtifactは更新していない。次回は、検索結果の段階で幼児一般・家庭で試せる題材に絞ってから取る。
- 2026-11-17: 追加なし(見送り)。検索語は preschool RCT parents emotion/praise/routines、systematic review toddlers feeding/bedtime/reading、Scientific Reports preschool RCT、BMC cluster RCT preschool、cohort toddlers sleep/play。全文を最後まで読めた2件(上の表)は基準外。Frontiers の xml URL(public-pages-files-2025.frontiersin.org/.../xml)は offset 0・39885・79770 で、PDF URL は offset 0・39000 で逐語で読めた。この実行でも add_repo と claude-artifacts のツールは見つからず、非公開Artifactは更新できなかった(未確認:環境の設定)。
- 2026-11-18: 追加なし(見送り)。検索語は preschool RCT parents PLOS ONE/Frontiers、meta-analysis parent-child shared activity、low-sweet snacks RCT。候補は上の2件と、見送り済みの PLOS Digital Health(pdig.0001357)の再出現。ScienceDirect(S000291652600081X)は本文が機関ログイン必須で要旨しか読めない。Frontiers(fpsyg.2026.1903843)は offset 0・39000・78000 で最後の節まで読めた。この実行では add_repo と claude-artifacts のツールは見つからず、追加が無いのでArtifactは更新していない。リポジトリは既にあり main に切替えて git pull --ff-only origin main で最新。次回は、全文が読めて、20人超の群で主要な結果に差があるRCT/メタ分析を、検索結果の段階で規模を確かめてから取る。
- 2026-11-19: 追加なし(見送り)。検索語は preschool RCT parents PLOS ONE/Frontiers 2026、toddlers meta-analysis responsive feeding、Developmental Science praise。上の3件を確認して基準外。PMC9103127(Nutrients)は web-fetch で offset 0・39000・78000 とも逐語で読めた(確認画面なし)。Wiley(onlinelibrary.wiley.com と doi.org)は client_error。web-fetch エージェントは検索用のURLを組み立てられないので、PMC版は直接URLが要る。リポジトリは HEAD が detached だったので main に切替えて git pull --ff-only で最新。追加が無いのでArtifactは更新していない。次回は、検索結果の段階で子どもの結果(観察・測定)があり、人数が数百人規模のPLOS・Frontiers・MDPIの試験かメタ分析に絞る。
- 2026-11-21: 追加なし(見送り)。検索語は preschool RCT parents 2026、meta-analysis executive function / self-regulation play、toddler tantrums / bedtime RCT、large RCT toddlers 2-5。候補は上の2件で基準外。ほかは見送り済みの睡眠試験(frsle.2025.1722530、Shiels、JAMA Pediatrics)の再出現。web-fetch は PDF/HTML を約39,900字で切って以降を要約にする(offset を指定できなかった回あり)。この実行では add_repo と claude-artifacts のツールは使わず、追加が無いのでArtifactは更新していない。リポジトリは HEAD が detached だったので main に切替えて git pull --ff-only origin main で最新。次回は、検索結果の段階で見送り表と照らし、要旨と本文の数字が一致する、幼児一般のRCT/メタ分析を探す。
- 2026-11-22: 追加なし(見送り)。検索語は preschool RCT parents 2026 PLOS/Frontiers/MDPI、meta-analysis bedtime/mealtime/emotion coaching、cluster RCT sleep/language、meta-analysis shared reading/play。確認した5件は上の表のとおりで基準外(多くは約40,000字以降が逐語で読めず、offset を指定できなかった)。PLOS ONE の article/file?type=printable は RATE_LIMIT_EXCEEDED、article?id=10.1371/journal.pone.0337043 は別の論文(pone.0264514)を返した。PMC12337541 は確認画面。この実行では add_repo と claude-artifacts のツールは見つからず、追加が無いのでArtifactは更新していない。リポジトリは既にあり main に切替えて git pull --ff-only origin main で最新。次回は、検索結果の段階で、幼児一般・家庭で試せる題材・主要結果に差があるRCT/メタ分析を3件以上並べてから、web-fetch を1件ずつ取る。
- 2026-11-23: 追加なし(見送り)。検索語は preschool RCT parents 2026 PLOS/Frontiers/Nature、meta-analysis pretend play/music/nap/shared reading、cluster RCT toddlers BMJ Open/Pediatrics。確認した3件(上の表)は基準外。Frontiers(education・psychology)は web-fetch で本文の約22〜27%までしか逐語で読めず、後半は要約になった。add_repo・claude-artifacts のツールは使わず(リポジトリは既にあり main に切替えて pull で最新)、追加が無いのでArtifactは更新していない。次回は、検索結果の段階で見送り表と既存記事を先に照らし、PLOS・MDPI など逐語で最後まで読める出版社の、幼児一般のRCT/メタ分析を探す。
- 2026-11-24: 追加なし(見送り)。検索語は preschool RCT parents 2026 PLOS/Frontiers/MDPI、meta-analysis family mealtimes/bedtime/free play。候補は上の2件で基準外(PMC 2件は確認画面、PLOS ONE の doi.org は PROVENANCE_REQUIRED で未確認)。Frontiers の full ページは web-fetch で offset 0・39000・78000 と取り直すと最後まで逐語で読めた。この実行では add_repo と claude-artifacts のツールは見つからず、追加が無いのでArtifactは更新していない。リポジトリは既にあり main で git pull --ff-only により最新。次回は、検索結果の段階で見送り表と照らし、本文と表の数字が合いそうな、幼児一般のRCT/メタ分析を探す。
- 2026-11-25: 追加なし(見送り)。検索語は preschool block play spatial RCT、toddler gesture pointing longitudinal、bilingual preschool、nature daycare RCT。全文を最後まで読めた2件(上の表)は基準外。この実行でも add_repo / claude-artifacts のツールは見つからず、Artifact更新はできなかった(未確認:環境の設定)。
- 2026-11-26: 追加なし(見送り)。検索語は preschool RCT parents PLOS ONE 2026、meta-analysis sleep/play/feeding、toddler tantrums parent intervention、MDPI preschool mealtime。確認した候補は上の3件で、本文を最後まで確かめられた基準内の研究がなかった。PMCは www.ncbi.nlm.nih.gov が pmc.ncbi.nlm.nih.gov へ302し、転送先が PROVENANCE_REQUIRED になる。この実行では add_repo と claude-artifacts のツールは見つからず(リポジトリは既にあり main に切替えて pull で最新)、追加が無いのでArtifactは更新していない。次回は、PLOS・Frontiers の全文ページで、幼児一般・家庭で試せる題材・主要結果に差がある試験を、検索結果の段階で3件以上並べてから取る。
- 2026-11-27: 追加なし(見送り)。検索語は preschool RCT parents 2026 PLOS ONE、meta-analysis shared reading/play/sleep/feeding、cluster RCT home-based、bedtime/tantrum RCT、storytelling/emotion talk RCT。確認した候補は上の2件と、見送り済みの PLOS Digital Health(pdig.0001357)・社会性の絵本(fpsyg.2025.1569925)の再出現で、基準を満たす研究がなかった。Frontiers は約39,900字で切れ、後半は要約になる。この実行では add_repo と claude-artifacts のツールは見つからず、追加が無いのでArtifactは更新していない。リポジトリは既にあり main に切替えて git merge --ff-only origin/main で最新。次回は、見送り表と検索結果を先に照らし、PLOS・PMC以外の全文が読める出版社の、幼児一般のRCT/メタ分析を探す。
- 2026-11-28: 追加なし(見送り)。検索語は father involvement meta-analysis、preschool sleep duration meta-analysis、toddler parent-child interaction RCT、child-led play RCT。候補は幼児の睡眠時間と後の行動・認知(5つの欧州コホートの個人参加者データメタ分析, 2024)。Springer と PMC(PMC10805899)の本文は、web-fetch が PROVENANCE_REQUIRED(許可の確認に答えがなく、再試行不可)で読めなかったため、本文を確かめられず選ばなかった。この回は本文取得ができず、他の候補の確認まで進めなかった。
- 2026-11-29: 追加なし(見送り)。検索語は preschool RCT parents PLOS ONE 2026、meta-analysis sleep/play/screen、cluster RCT toddlers、motor skills/tantrums/picky eating。確認した候補は上の2件で基準外。PMC(PMC8656792)は PROVENANCE_REQUIRED で読めず(未確認)。web-fetch は1件ずつ、offset 0・39000・78800 で Frontiers を最後まで逐語で読めた。この実行では add_repo と claude-artifacts のツールは見つからず(リポジトリは既にあり main に切替えて ff で最新)、追加が無いのでArtifactは更新していない。次回は、家庭で試せる題材で、対照群の脱落が小さく主要結果に差がある幼児一般のRCT/メタ分析を、検索結果の段階で3件以上並べてから取る。
- 2026-11-30: 追加なし(見送り)。検索語は toddlers preschool RCT parents 2026 Frontiers、meta-analysis singing / nap / technoference、picture book prosocial、outdoor free play RCT、Triple P meta-analysis。確認した候補は上の2件と、見送り済みの絵本と向社会行動(fpsyg.2025.1569925)の再出現で、基準外。この実行でも add_repo / claude-artifacts のツールは見つからなかった(Artifactは更新していない)。
- 2026-12-01: 追加なし(見送り)。検索語は preschool RCT parents PLOS ONE 2026、toddlers meta-analysis play language、cluster RCT sleep/mealtime/emotion、bedtime story / reading RCT、parenting meta-analysis 2–5 years。取得を試みたのは上の1件(基準外)。ほかは見送り済み(PLOS ONE 0340068、画面時間のメタ分析、JMIR 70886 など)の再出現か、医療・療育寄り(DLD・ADHD・知的障害)で選ばず。nature.com 系・ora.ox.ac.uk 等は未取得(未確認)。この実行では add_repo と claude-artifacts のツールは使わず(リポジトリは既にあり git pull --ff-only で最新)、追加が無いのでArtifactは更新していない。
- 2026-12-02: 追加なし(見送り)。検索語は preschool RCT parents PLOS ONE 2026、vegetables repeated exposure meta-analysis、outdoor/sleep/screen。確認した候補は上の2件で基準外。eprints.whiterose.ac.uk のPDFは web-fetch で offset 0・39911・79822 と取り直すと逐語で読めた(参考文献の一部は要約)。PubMed・OUPは読めず。この実行では add_repo と claude-artifacts のツールは使わず(リポジトリは既にあり main で ff 済み)、追加が無いのでArtifactは更新していない。次回は、検索結果の段階で見送り表と照らし、機関リポジトリでなく出版社の全文HTML(PLOS・Frontiers・MDPI)から、幼児一般のRCT/メタ分析を探す。
- 2026-12-03: 追加なし(見送り)。検索語は preschool RCT parents PLOS/Sci Rep/BMC、meta-analysis nap/free play/picture book、outdoor play/picky eating。全文を読めた2件(上の昼寝・外あそび。ScienceDirect の OA 論文は web-fetch で offset 0・39924 により最後近くまで逐語で読めた)は基準外。この実行では add_repo と claude-artifacts のツールは見つからず、追加が無いのでArtifactは更新していない。次回は、幼児一般・結果の数字が一貫する試験を、検索結果の段階で年齢範囲を確かめてから取る。
- 2026-12-04: 追加あり(Developmental Psychology 2013, Laski & Siegler。数字すごろくの数え方の実験。cmu.edu の全文PDF)。検索語は number board games preschool、Ramani Siegler PDF。最新の研究に絞らず、長く知られた知見を著者の大学サイトの全文で確かめると、基準を満たせた。反対の結果の試験(James-Brabham ら, 2024。Loughborough大学のリポジトリの要旨)は注意に入れた。add_repo / claude-artifacts のツールは無く、非公開Artifactは Artifact ツールで更新できた(index.html は外側の枠を除いて再公開し、files で research.html・share.html を差し替え)。公開ページは web-fetch が PROVENANCE_REQUIRED で開けず、GitHubのデプロイ成功だけ確認した。
- 2026-12-05: 追加あり(Child Development 2021, Leonard ら。大人が代わりにやると幼児のねばりが短くなる傾向)。候補は1件目で基準を満たした。長めの知見でも、著者サイトの全文PDFが読める研究から探すとうまくいく(2回目)。公開ページは web-fetch が PROVENANCE_REQUIRED で開けず、GitHubのデプロイ成功だけ確認した。非公開Artifactは Artifact ツールで更新した。
- 2026-12-06: 追加あり(Psychological Science 2018, Watts ら。おやつを待つ力の追跡)。長く知られた研究と、その確かめ直しは PMC の全文が offset 0・39000・78000・117000 で最後まで読めた。同じデータの再分析(Michaelson & Munakata 2020, escholarship)の反対の結果は注意に入れた。本文の表番号などに小さな誤記があるが、主な数字は本文と表で一致。
- 2026-12-07: 追加あり(Child Development 2013, Gunderson ら。1〜3歳の親のほめ方と7〜8歳の考え方)。検索語は Gunderson parent praise PMC。PMC3655123 は web-fetch の offset 0・39894 で本文の約79,800字(結果・限界まで)が逐語で読め、確認画面なし(約107,000字中、残りは参考文献など)。DOI は未開封(doi.org は PROVENANCE_REQUIRED のことが多い)。長く知られた知見を PMC の全文で確かめる方法が3回続けてうまくいった。Artifact は Artifact ツールで更新する。
- 2026-12-08: 追加あり(Developmental Psychology 2008, Warneken & Tomasello。ごほうびと1歳8か月ごろのお手伝いの実験。Max Planck研究所の著者所属機関のPDFは1回で全文が読めた)。書誌は scholars.duke.edu の記録でも一致。野菜と食事の声かけの2件は上の表のとおり見送り。ごほうびの効果に反対する結果の研究は、今回の検索では見つけていない(未確認)。長く知られた短い論文を、研究機関のPDFで確かめる方法がうまくいった。
- 2026-12-09: 追加あり(PNAS 2013, Kurdziel ら。園の昼寝と絵の場所の記憶。PMC3808582 は offset 0・39894 で全文が読めた)。上の表の2件は見送り。要旨と考察で昼寝の習慣による違いの説明が合わない点と、77人→40人の絞り込みは、記事の注意に控えめに書いた。Artifact は Artifact ツールで更新する。
- 2026-12-10: 追加あり(Infant Behavior and Development 2018, Dauch ら。おもちゃ4つと16個で比べた幼児の遊び)。検索は「fewer toys toddlers play」で、著者の大学サイトのPDFが見つかった。長く知られた知見を著者サイトの全文で確かめる方法が続けてうまくいった。PDFの「63%多い」は表の平均(11と7)から計算すると約57%で合わないため、記事には使わなかった。add_repo は使わず(リポジトリは既にあり main で ff)。
- 2026-12-11: 追加あり(Frontiers in Psychology 2017, Strouse & Ganea。紙と電子絵本の読み聞かせの違い)。検索は「picture book」の分野で、見送った1件(上の表, leeks)のあとに2件目で基準を満たした。frontiersin.org の /pdf URL は web-fetch の offset 0 と 39000 で最後まで逐語で読めた。/full と doi.org は PROVENANCE_REQUIRED で開けず、出典のURLは読めた /pdf にした。動物の名前のテストなど、本文内で食い違う分析は記事の結論に使わず、表と本文が一致する親子の行動の数字だけを使った。add_repo は使わず(リポジトリは既にあり ff で最新)。
- 2026-12-12: 追加あり(Am J Clin Nutr 2007, Fisher ら。主菜の量と5〜6歳の食べる量の実験。PMC2531150 は offset 0・39000 で全文が読め、確認画面なし)。検索語は preschool vegetable repeated exposure、toddler tantrums、parent smartphone toddler、portion size Fisher。野菜の食べ慣れ3件、スマホ1件、指さし1件を見送り(上の表)。食事の分野は、先に結果が1つの数字(量)で読める実験から探すと通りやすい。doi.org は開けないため、出典URLは PMC。
- 2026-12-13: 追加あり(Cognition 2011, Bonawitz ら。大人が遊び方を教えると幼児の探索が減る傾向。PMC3369499 は offset 0・39894 で全文が読め、確認画面なし)。先に背景テレビの研究を2件確かめて見送り(上の表)。doi.org は PROVENANCE_REQUIRED で開けず、出典URLは PMC。長く知られた実験を PMC の全文で確かめる方法がうまくいった。
- 2026-12-14: 追加あり(Cognition 2013, Kidd ら。約束が守られたあとの幼児の待ち時間の実験。PMC3730121 は offset 0・39893 で全文が読め、確認画面なし)。1件目で基準を満たした。検索語は Rational snacking Kidd。追試・反対の結果は今回の検索では見つけていない(未確認)。「9人の男子と5人の女子」の表記は1群分と読めるが明記がないため使わなかった。
- 2026-12-15: 追加あり(Developmental Science 2011, Gunderson & Levine。目の前の物の数の話と幼児の数の理解。PMC3177161 は offset 0・39894 で本文が最後まで読め、確認画面なし)。画面の切り上げ方の研究は本文が取れず見送り(上の表)。長く知られた研究を PMC の全文で確かめる方法がうまくいった。本文の一部の説明(73%の内訳、テストの合格基準)に食い違いがあるが、記事に使った数字は本文と表で一致。
- 2026-12-16: 追加あり(Advances in Nutrition 2016, Johnson。幼児の野菜の好みの総説。PMC4717879 は web-fetch の offset 0・39894・79788 で、本文と結論・今後の課題まで逐語で読めた(参考文献92番の途中まで)。検索語は bedtime routine、temper tantrum、mindfulness parenting。かんしゃくの原著は全文リンクがなく、PMC・ERICの論文は小規模か臨床寄りで見送り(上の表)。総説は検索方法が本文にないため、限界に明記した。助成(ポテトの研究団体)も限界に書いた
- 2026-12-17: 追加あり(Child Development 2014, Roseberry ら。ビデオ通話と録画で幼児の動詞の覚え方を比べた実験。PMC3962808 は offset 0・39894 で本文が最後まで読め、確認画面なし)。1件目で基準を満たした。検索語は Skype me toddlers。本文の自由度と効果量に誤記があるため、記事には平均の割合だけを使った。画面・メディアは今回が初めての分野。追試・反対の結果は今回は確かめていない(未確認)。add_repo は使わず(リポジトリは既にあり main を ff で最新)。
- 2026-12-18: 追加あり(Developmental Psychology 2012, Levine ら。パズルあそびと4歳半ごろの空間課題。PMC3289766 は web-fetch の offset 0・39894 で、前付けから考察・謝辞まで読めた。未読は付録の後半と参考文献)。検索語は emotion words parent talk、Rowe Goldin-Meadow gesture、Levine early puzzle play。身ぶりの研究2件は上の表のとおり見送り。web-fetch の要約が「全文読めた」と誤って伝えることがあり、字数で確かめた。doi.org は未確認(PMCのメタデータの値を使用)。
- 2026-12-19: 追加あり(Scand J Med Sci Sports 2020, McGowan ら。体を動かす20分の学習と、そのあとの集中。51人のクロスオーバー実験)。検索は preschoolers physical activity break attention。著者の大学サイトのPDF(hbcl.msu.edu)は offset 0 の1回で最後まで読めた(44,780字)。昼寝と感情の実験(deepblue のPDFは本文でなくHTMLが返った)は小規模で見送り(上の表)。本文の自由度・強度の割合(『半分』と68%)に食い違いがあるため、記事には平均と声かけ回数だけを使った。doi.org は未開封。web-fetch は PMC 3〜4件を並べて頼むと後半が要約になるので、候補の確認は1〜2件ずつにする。
- 2026-12-20: 追加なし(見送り)。検索語は preschoolers distraction waiting、toddler bedtime regularity、autonomy support choice、pretend play emotional control、no touch。全文を最後まで読めた3件(上の表)はいずれも、数字の食い違い・効果の小ささ・家庭に落とし込みにくい、のどれかで基準外。PMC8802749 と aep-arts.org の PDF は web-fetch の offset 0 と約39,900字で最後まで逐語で読めた。睡眠(Frontiers in Sleep 2023, frsle.2023.1197297)は候補に挙げただけで未取得(未確認)。非公開Artifactは追加が無いので更新していない。次回は、小規模でも表と本文の数字が合う実験を、検索結果の段階で人数と主要結果の差を確かめてから取る。
- 2026-12-21: 追加あり(Child Development 2009, Frazier ら。幼児の「なぜ?」への答え方と子どもの反応。PMC2784636 は web-fetch の offset 0・39894・79788 で最後まで逐語で読め、確認画面なし)。検索語は toddlers helping parents reactions、Frazier Gelman Wellman。1件目(Warneken 2013, eva.mpg.de のPDF。offset 0・39863 で全文読めた)は数字の食い違いと脱落で見送り(上の表)。本文の納得の割合(11.1%と11.6%)が食い違うため、記事では該当の数字を使わず、表と本文が一致する数字だけを使った。doi.org は未開封(PMCの表記を使用)。
- 2026-12-22: 追加あり(Child Development 2013, Brownell ら。18か月と24か月の51人の「分ける」実験。PMC3578097)。検索語は emotion words / toddlers sharing / preschool sleep。感情の承認と幼児のねばり(Developmental Psychology 系, PubMed 38695535)は PubMed が確認画面、大学リポジトリのPDFは JavaScript 必須の読み込みページで本文を取れず見送り(未確認)。PMC3578097 は web-fetch の offset 0 では方法の途中(約39,894字)で切れ、offset 39894 と 79788 で結果・考察・限界まで読めたが、方法の節(課題と合図の詳細)は逐語で読んでいない。記事には結果の数字と要旨の人数だけを使った。doi.org は未開封(PMCの表記を使用)。
- 2026-12-23: 追加あり(Child Development 2013, Fisher ら。ガイドつきの遊びと図形の見分け。著者所属の研究室サイトのPDF templeinfantlab.com は web-fetch の1回(30,349字)で全文が読めた)。検索語は guided play preschoolers Child Development。睡眠の実験(Berger 2011)は小規模で見送り済みのため選ばず。本文の統計に小さな誤記(三次の対比 F=2.21 で p<.01、p値の丸め、15分と13分)があるため、記事には表の平均と主要な事後比較だけを使った。DOIは本文の印字(doi.org は未開封)。web-fetch は引用が短く制限されるため、数字は表の値を逐語で出してもらって確かめた。
- 2026-12-24: 追加あり(Journal of Family Psychology 2011, Hale ら。寝る前のお話・歌などの習慣と、2年後の睡眠・語彙。PMC3134391)。検索語は elaborative reminiscing、mental state talk、bedtime routine cohort。思い出話の研究(上の表)は対象と規模で見送り。PMC3134391 は web-fetch の offset 0・39894 で結果・考察・限界まで逐語で読め、確認画面なし(79,788以降は参考文献)。本文の「約0.3時間/0.2時間」は表の0.26/0.16の丸めのため、記事には表の値を使った。doi.org は未開封(PMCの表記を使用)。取得は web-fetch エージェントへの SendMessage で offset を指定して続けると通りやすい。
- 2026-12-25: 追加あり(Psychological Science 2018, Romeo ら。家庭の録音で数えた大人と子の「やりとり」の回数と、ことばの得点・脳の反応。36人、4歳半〜6歳10か月)。検索語は moral stories honesty、conversational turns Romeo。正直さの研究は有料で見送り(上の表)。MIT の機関PDFは web-fetch の offset 0 で約39,800字まで、offset 39837 で最後まで逐語で読めた。volume/issue は本文になく、DOIも doi.org は未開封のため、出典は雑誌名・年・DOI・PDFのURLだけにした。ことばの分野が既存記事と近いが、「やりとり」の回数という別の角度で選んだ。
- 2026-12-26: 追加あり(Developmental Psychology 2011, Cole ら。待つ場面での怒りと気そらしの、18〜48か月の変化。PMC3134567 は web-fetch の offset 0・39894・79788 で最後まで逐語で読め、確認画面なし)。検索語は Weisleder Fernald、toddler distraction waiting。1件目(Fernald 2013, PMC3582035)は上の表のとおり見送り。PMC3134567 は成長モデルの表と本文にp値・符号の食い違いが多く、abstractと結果も合わない箇所があるため、記事には表1・2の平均だけを使い、検定の数字は使わなかった。1区間=15秒の換算は目安と明記した。doi.org は未開封(出典は PMC と DOI の印字。pure.psu.edu の記録でも書誌が一致)。web-fetch の取得は、1件ずつ offset を指定して頼むと全文が読めた。
