"""
研發中心 block — 重新分類 + 產品截圖

2026-12-22 改版：
  原本研發中心卡片散在 template.html 裡，分類是舊的（「📱 手機 APP / LINE 系統」、
  「🎮 網頁遊戲」、「📦 倉儲管理 / 🎤 卡拉OK」混在一起），而且沒有任何截圖。

  現在改為：
    1. 四大分類：遊戲開發 / 系統開發 / APP 開發 / 工具開發
    2. 每張卡片都有真實截圖（放在 repo 的 rd-shots/ 目錄）
    3. 記憶體清理是 APK，沒有網頁版可截圖 -> 用圖示佔位

分類順序與內容由 CATEGORIES 決定；要增減專案只要改這個清單。
"""
from __future__ import annotations

import base64
import os

# 截圖放在 repo 的 rd-shots/ 目錄（GitHub Pages 路徑）
# 截圖以 base64 內嵌：報告是單一 HTML 檔，放桌面或傳給別人都能顯示
SHOT_BASE = "rd-shots"
SHOT_DIR = r"C:\Users\SUKM\Desktop\GYC-warehouse-repo\rd-shots"


def _shot_data_uri(filename):
    """Read a screenshot and return a base64 data URI (empty on failure)."""
    path = os.path.join(SHOT_DIR, filename)
    try:
        with open(path, "rb") as f:
            raw = f.read()
        ext = os.path.splitext(filename)[1].lstrip(".").lower() or "jpg"
        mime = "jpeg" if ext in ("jpg", "jpeg") else ext
        return "data:image/%s;base64,%s" % (mime, base64.b64encode(raw).decode("ascii"))
    except OSError:
        return ""

# ─── 分類定義 ────────────────────────────────────────────────
CATEGORIES = [
    {
        "label": "🎮 遊戲作品集",
        "projects": [
            {
                "icon": "🎮", "name": "國研 AI 遊戲作品集",
                "date": "2026/12/22",
                "desc": "全部遊戲已移出本 repo，集中到獨立作品集網站。"
                        "小雞快跑觀戰／實戰、拯救台北101、叢林槍戰突圍、銀河街戰士、"
                        "氣球小丑 FPS、DE_DUST2 系列、鋼鐵工廠、Pelican on Wheels —— "
                        "每款都是單一 HTML 檔、Three.js 與貼圖內嵌、離線自足。",
                "tech": ["Three.js", "WebGL", "Web Audio", "離線自足"],
                "href": "https://sukmff-oss.github.io/games/", "link": "🎮 進入作品集",
                "shot": "showcase",
            },
            {
                "icon": "🪽", "name": "Pelican on Wheels",
                "date": "2026/12/23",
                "desc": "程序化 3D 動畫短片：一隻鵜鶘騎上自行車奔向海岸。"
                        "模型與紋理由程式碼生成，含景深、Bloom、電影級調色與粒子特效。",
                "tech": ["Three.js", "動畫短片", "程序化生成"],
                "href": "https://sukmff-oss.github.io/games/pelican-on-wheels.html",
                "link": "🪽 開始觀賞", "shot": "pelican-on-wheels",
            },
            {
                "icon": "🐔", "name": "小雞快跑-觀戰",
                "date": "2026/12/21",
                "desc": "3D 對戰觀戰秀：10 名 Bot 全自動對戰，警察護送小雞回 A 點、歹徒搶 B 點。"
                        "5 張地圖輪替（新增北京城），中文語音播報擊殺稱號。",
                "tech": ["Three.js", "WebGL", "Web Audio", "5 張地圖"],
                "href": "https://sukmff-oss.github.io/games/chick-run.html",
                "link": "🐔 開始觀戰", "shot": "chick-run",
            },
            {
                "icon": "🎯", "name": "小雞快跑-實戰",
                "date": "2026/12/21",
                "desc": "第一人稱實戰：加入 CT / T 隊，與 10 名 Bot 同場護送小雞回 A 點。"
                        "準心、開鏡 ADS、跳躍、牆上彈孔、中文擊殺稱號。",
                "tech": ["Three.js", "FPS", "離線自足"],
                "href": "https://sukmff-oss.github.io/games/cs2-5v5.html",
                "link": "🎯 開始對戰", "shot": "cs2-5v5",
            },
            {
                "icon": "🏭", "name": "鋼鐵工廠 · 警匪雙回合",
                "date": "2026/12/13",
                "desc": "警匪攻守互換：第一回合當綁匪守據點，第二回合當警察突入救人。"
                        "AK-47 半自動射擊、護甲與戰術裝備狀態。",
                "tech": ["Three.js", "FPS", "雙回合"],
                "href": "https://sukmff-oss.github.io/games/steel-factory.html",
                "link": "🏭 進入戰場", "shot": "steel-factory",
            },
            {
                "icon": "🎖️", "name": "DE_DUST2 THREE STRIKE",
                "date": "2026/12/04",
                "desc": "向 CS 1.6 致敬的回合制戰術射擊：CT 押解人質撤退、T 隊放置炸彈進攻。"
                        "含購買裝備、AI 難度選擇、曳光彈與頭部爆擊。",
                "tech": ["Three.js", "回合制", "戰術射擊"],
                "href": "https://sukmff-oss.github.io/games/dust2-three-strike.html",
                "link": "🎖️ 開始作戰", "shot": "dust2-three-strike",
            },
            {
                "icon": "🎯", "name": "DE_DUST2 STRIKE · 沙漠反恐先鋒",
                "date": "2026/12/01",
                "desc": "最早的第一人稱射擊版本：繁體中文 HUD、命中標記與受傷泛紅。"
                        "雙回合攻防 —— 第一回合扮演恐怖份子 T 鎮守沙漠遺跡拱廳、保護人質，"
                        "第二回合扮演反恐特警 CT 從巷道推進。含可擊碎玻璃窗、可破壞木箱、油桶連鎖引爆與自動開合的雙扇木門。",
                "tech": ["Three.js", "FPS", "雙回合"],
                "href": "https://sukmff-oss.github.io/games/dust2-strike-early.html",
                "link": "🎯 開始作戰", "shot": "dust2-strike-early",
            },
            {
                "icon": "🏙️", "name": "拯救台北101",
                "date": "2026/09/24",
                "desc": "3D 第一人稱射擊：營救人質、守住台北 101 大樓。含 GLB 槍械模型團隊。",
                "tech": ["Three.js", "GLB"],
                "href": "https://sukmff-oss.github.io/games/blockade-strike/index.html",
                "link": "🏙️ 進入戰場", "shot": "blockade",
            },
            {
                "icon": "🌴", "name": "叢林槍戰突圍",
                "date": "2026/07/17",
                "desc": "2.5D 等距視角射擊：叢林戰場生存，一波波敵人壓境。",
                "tech": ["Canvas 2.5D", "Isometric"],
                "href": "https://sukmff-oss.github.io/games/shooter-game.html",
                "link": "🌴 進入叢林", "shot": "shooter",
            },
            {
                "icon": "🎈", "name": "氣球小丑 FPS",
                "date": "2026/06/20",
                "desc": "地鐵月台跑酷射擊：氣球小丑主題的第一人稱射擊挑戰。",
                "tech": ["Three.js", "FPS"],
                "href": "https://sukmff-oss.github.io/galaxy-game/metro-runner.html",
                "link": "🎈 開始挑戰", "shot": "balloon-clown",
            },
            {
                "icon": "🚀", "name": "銀河街戰士",
                "date": "2026/05/27",
                "desc": "銀河系的街機式射擊：穿梭星際戰線，回歸街機手感。",
                "tech": ["Three.js", "街機"],
                "href": "https://sukmff-oss.github.io/galaxy-game/",
                "link": "🚀 進入銀河", "shot": "galaxy",
            },
            {
                "icon": "🎲", "name": "OnLine · 多人連線 RPG",
                "date": "2026/12/24",
                "desc": "多人連線 MMO 風格 RPG：8 職業輪盤（劍士／魔法師／弓箭手／魔劍士／聖導師／"
                        "召喚術師／格鬥家／夢幻騎士）、元素技能樹、多頻道大廳與邀請碼，"
                        "房主可開全螢幕 16:9 開戰。已上線專用遊戲伺服器：多人同房即時同步、"
                        "跨裝置聊天與組隊；帳號以角色碼保存，退出遊戲後等級、金幣、道具、寵物"
                        "全部保留，換裝置貼上角色碼即可登入同一角色。",
                "tech": ["Canvas", "多人連線", "8 職業", "React"],
                "href": "https://sukmff-oss.github.io/games/online-mmo.html",
                "link": "🎲 進入大廳", "shot": "online-mmo",
            },
            {
                "icon": "🐴", "name": "深淵獵寶者",
                "date": "2026/12/25",
                "desc": "線上多人刷寶 RPG：四名角色（精靈弓手・銀髮騎士・星辰法師・紫髮劍姬）"
                        "四關依序 35／40／45／50 波，每波之後 +5 波，刷完一關才進下一關。"
                        "自動攻擊與雙技能（治癒／烈焰爆發／三連箭）、轉生與轉生技解鎖、"
                        "鍛造、背包裝備、神侍養成四條養成線。雲端存檔，玩家 ID 與角色名"
                        "分開顯示，進遊戲前可先改名；排行榜公開戰力排行，"
                        "並有全地圖小地圖即時顯示全關卡進度。",
                "tech": ["Canvas", "線上多人", "自動戰鬥", "Cloudflare Workers"],
                "href": "https://abyss-loot-game.abyss-loot.workers.dev/",
                "link": "🐴 進入深淵", "shot": "abyss-loot-game",
            },
            {
                "icon": "🏭", "name": "廢棄工業園區 3D",
                "date": "2026/12/23",
                "desc": "波次制第一人稱射擊：進入黃昏封鎖區的主廠房，利用集裝箱與水泥掩體"
                        "清除一波波武裝敵人。含生命／護甲狀態、三種武器切換、紅白油桶可引爆；"
                        "手機左搖桿移動＋拖曳右半屏瞄準，電腦 WASD＋滑鼠拖曳雙操作。",
                "tech": ["Three.js", "FPS", "波次制"],
                "href": "https://sukmff-oss.github.io/games/abandoned-industrial-park.html",
                "link": "🏭 開始行動", "shot": "industrial-park",
            },
        ],
    },
    {
        "label": "⚙️ 系統開發",
        "projects": [
            {
                "icon": "🍽️", "name": "LINE 點餐整合系統",
                "date": "2026/05/16",
                "desc": "LINE Bot + Google Apps Script 點餐流程，拍照建單、標籤列印、前後端整合。",
                "tech": ["LINE Bot", "Google Apps Script", "GitHub Pages", "LIFF"],
                "href": "https://sukmff-oss.github.io/pink-run-order/kitchen.html",
                "link": "🔗 開始點餐",
                "shot": "line-order",
            },
            {
                "icon": "🍚", "name": "康康滷肉飯 · 掃碼點餐",
                "date": "2026/12/23",
                "desc": "手機掃碼點餐系統：超值套餐／主食類／煎點小點／湯品類四大分類，"
                        "套餐 A–D 與單品價目、購物車與廚房接單，營業資訊可自行填寫。"
                        "測試版訂單只存在本機瀏覽器，正式版需串接後端。",
                "tech": ["HTML5", "響應式介面", "掃碼點餐", "測試版"],
                "href": "https://sukmff-oss.github.io/games/kangkang-luwei-order.html",
                "link": "🍚 開始點餐",
                "shot": "kangkang-luwei",
            },
            {
                "icon": "📦", "name": "國研化工智能倉儲管理系統",
                "date": "2026/05/12",
                "desc": "員工出入庫管理：庫存查詢、入庫／出庫作業、雲端同步，支援手機掃描直接開啟。",
                "tech": ["localStorage", "JSONBin API", "GitHub Pages", "PWA"],
                "href": "https://sukmff-oss.github.io/GYC-warehouse/admin_new.html",
                "link": "🔗 進入系統",
                "shot": "warehouse",
            },
            {
                "icon": "🎤", "name": "KTV 點唱系統",
                "date": "2026/05/27",
                "desc": "YouTube 歌曲點唱與歌單管理，手機操作介面，支援多人點歌與播放佇列。",
                "tech": ["YouTube API", "JavaScript", "響應式介面"],
                "href": "https://sukmff-oss.github.io/ktv-song/", "link": "🔗 開始點唱",
                "shot": "ktv",
            },
        ],
    },
    {
        "label": "📱 APP 開發",
        "projects": [
            {
                "icon": "🧹", "name": "記憶體清理",
                "date": "2026/04/14",
                "desc": "Android 記憶體清理工具，一鍵釋放記憶體、提升手機流暢度。安裝包直接下載。",
                "tech": ["Android", "APK", "記憶體優化"],
                "href": "https://files.catbox.moe/lofpzl.apk", "link": "⬇️ 下載 APK",
                "shot": None,          # APK 沒有網頁版可截圖 -> 圖示卡片
            },
        ],
    },
    {
        "label": "🧰 工具開發",
        "projects": [
            {
                "icon": "🗺️", "name": "CS 經典設計（GDD + 原始碼）",
                "date": "2026/05/27",
                "desc": "反傳奇 Dust2 的完整設計文件（GDD）＋原始碼，含地圖、武器、平衡數值。",
                "tech": ["GDD", "Node.js"],
                "href": "https://github.com/sukmff-oss/dust2-game",
                "link": "🔗 前往 GitHub",
                "shot": None,          # 設計文件沒有遊戲畫面 -> 圖示卡片
            },
            {
                "icon": "🧍", "name": "3D模型工坊 v2",
                "date": "2026/12/25",
                "desc": "真實 3D 模型素材庫：5,050 個真實 GLB（Kenney CC0 遊戲資產庫／mint.gg／"
                        "3dassets.dev／Khronos 官方／Babylon.js Mixamo／three.js 官方／"
                        "Quaternius 角色動畫包／kayquer 巴西野生動物庫），"
                        "八類分類——人物 775、怪物 1,163、BOSS 388、座騎 623、武器 377、裝備 708、"
                        "環境 900、特效 116，每類皆達 100 個以上。"
                        "岩石、樹木、植物、圍籬已獨立歸入「環境」，不再混進怪物欄；"
                        "新增的「武器」與「特效」兩類是打怪時真正會用到的刀劍槍械與"
                        "火焰、閃電、衝擊波等技能視覺。"
                        "每個素材都有真實 3D 預覽縮圖，可直接看出模型長相再決定要不要載入。技能特效已擴充到 50 種，分火、雷、冰、光、暗、土、水、毒、混沌九大系列，另新增「⚔️ 武器流派」一欄 —— 八種武器／職業各有專屬外觀特效與專屬音效：⚔️ 刀劍（刀光迴旋、劍氣飛斬）、🪓 斧鎚（斧劈落下、錘擊震波）、🔱 長柄（長槍突刺、法杖脈衝）、🏹 弓箭（箭矢貫穿、萬箭齊發）、🔮 法術（法陣展開、火焰／冰霜／雷電法球）、🔫 槍械（槍口火焰、槍口硝煙）、💣 大砲（砲口轟擊、火箭彈道）、🌟 元素能量；專屬音效是從 600 個 CC0 音效中依關鍵字挑出的對應音效。素材全部分類已用視覺模型逐格判讀後重整（怪物＝亡靈魔物、座騎＝動物、BOSS＝王與重甲機甲、人物、武器、特效、裝備、環境）；左上預覽視窗固定 4:3 比例隨螢幕自動等比縮放，支援一鍵全螢幕 3D 視窗，並以 1.5 倍超取樣提升預覽畫質；裝備握持改用幾何分析：量測武器截面扁平度自動找出真正的握把端與握把點（握把方正、刃身扁平），劍不再抓在刀刃上、盾牌改抓背後把手、弓抓在中央握把，並依劍／匕首／斧／長柄／盾／弓六類自動校正朝向（刃朝上朝前、長柄槍頭朝前、盾面朝前、弓身直立）；修正「🦴 骨架」按鈕在真實骨骼模型上完全沒有畫出骨架線的問題（改用自繪骨架線，並依 bindMatrixInverse 對齊 KayKit 這類帶 Armature 縮放的模型），並新增「⚡️ 轉真實骨骼」一鍵自動綁骨 —— 把沒有骨骼的靜態模型直接綁成 16 根人型骨骼（頭／軀幹／雙臂／雙腿），立刻就能播放 10 組真實動作；新增「⚔️ 左手裝備／🛡️ 右手裝備」雙欄 —— 武器與盾牌會直接掛到角色的手部插槽骨骼（KayKit 的 handslotl／handslotr），跟著動作一起揮動，Skeleton Rogue 已實測左手持劍、右手持盾；素材庫新增 50 隻 Quaternius Ultimate Monsters CC0 怪物（會飛的惡魔、飛天火龍、巨大惡魔、史萊姆系、幽靈、獸人、雪怪等），全部帶真實骨骼與動畫（巨大系 14 組、史萊姆系 9 組、飛行系 8 組），並把既有 13 筆誤分類的龍／惡魔／鳳凰改回「怪物」分類；修正「所有人物扭曲變形」的嚴重缺陷 —— 程序化骨架的骨骼鏈每層都放 h/N、但鏈的起點沒落在模型底部，整條鏈浮在模型上方 box.min 處，SkinnedMesh 的 skinning 參考空間因此錯位，人物會被拉成一根長柱或壓扁；現改為第 1 根骨骼落在模型底面、之後每層累加一段，頭部與腳部頂點統一綁到端點骨骼（避免轉頭時頭被拉成尖錐），並在模型正規化縮放後重算 boneInverses 並重新 bind，A-Pose Male Character／Accordion Player／Afghan Man／Chibi Anime Swordsman 皆已恢復正常人形，Skeleton Rogue 等真實骨骼模型不受影響；依使用者要求「所有人物都裝上真實骨架」，「人物」分類的靜態模型現在載入時一律自動綁成 16 根 Mixamo 命名的人型骨骼（頭／軀幹／雙臂／雙腿），不再是沿主軸切段的鏈條；怪物／BOSS／座騎若看起來像人形（有脖子）也會自動綁真實骨骼，其餘（武器、裝備、環境）才用切段鏈條。同時修掉三個造成「所有人物嚴重扭曲」的根因：① 預覽取景時的「置中＋旋轉 180°」會改變模型的世界矩陣，必須在之後重算骨骼逆矩陣並重新綁定，否則 skinning 參考空間錯位、人物被拉成長柱；② 自動綁骨時骨骼與網格必須放在同一個座標空間，否則會變成拉長的布狀；③ 鏈式骨骼的旋轉會逐節累積，斬擊時手臂四節各轉 54° 會累計成 218°、把手臂扭成螺旋，現改為依鏈深度衰減（累計約 57°）。新增「⭐ 最愛」收藏功能：預覽視窗左下角有透明圓形★按鈕，可把「設計好的模組」（含當下的配色、造型、材質色與播放動作）或單純喜歡的模型隨時加入最愛；素材庫最前面新增「⭐ 最愛」分類欄，收藏的模型都集中在那裡，點一下就能載入並完整還原當初的設計，不用再一個個分類去找。素材卡右上角另有迷你★（加入／取消最愛）與右下角⬇️（單獨下載 .glb）；最愛工具列可「⬇️ 打包下載全部（ZIP）」一次把收藏的模型打包成壓縮檔，或清空最愛清單。收藏存在瀏覽器本機（localStorage），關掉網頁再回來仍然保留。同時修正模型尺寸量測的錯誤（applyBoneTransform 已含 bindMatrix，重複套用導致 X Bot 顯示 0.02×0.02×0.00 m、取景距離錯誤）。並把先前為你建好的 65 個模組預設放進「⭐ 最愛」——包含 50 隻會飛的惡魔、火龍、史萊姆等 CC0 怪物，9 隻 KayKit 職業人物（Skeleton 系列、劍士、法師、盜賊、戰士），以及 6 把武器與盾牌（Arming Sword、Longsword、Katana、Heater Shield、Kite Shield、Round Shield）；不喜歡的直接按卡片右上角的 🗑️ 刪除即可，刪掉的不會再自動加回來。最愛清單可以隨時整包下載成 ZIP，方便一次把喜歡的模組收進你的素材庫。並把先前為你建好、重新分類過的模型也一併預設放進「⭐ 最愛」，合計 102 個 —— 50 隻會飛的惡魔、火龍、史萊姆等 CC0 怪物、9 隻 KayKit 職業人物、6 把武器盾牌、Cartoon Wyvern、Cute Baby Dragon、Black Dragon、Chinese Dragon、Cartoon Devil Character、Fire Phoenix Bird、Stylized Fantasy Phoenix、Komodo Dragon 等改回「怪物」分類的模型，以及 Chibi Anime Swordsman、Chibi Wizard Character、Elf Archer Character 等 Q 版職業角色；不喜歡的直接按卡片右上角的 🗑️ 刪除即可，刪掉的不會再自動加回來。並修正「點擊華麗特效都不動（靜態）」的問題 —— 主迴圈裡有一行殘留的空 if（沒有主體），JavaScript 會把下一行的 fx.update(dt) 當成它的主體，導致特效只有在「顯示骨架線」開著時才會更新；移除後特效粒子每幀都會正常運動、飛散與淡出。同步修正會飛生物（展翅寬度是身高數倍）的模型定標與取景 —— 舊版以「最大尺寸」當身高會把飛天惡魔縮成 0.58m 且相機退到 80m 外導致畫面空白，現改為高度優先定標並剔除離群頂點、限制取景距離上限；新增「🗺️ 提示詞建模地圖」：輸入提示詞即可生成 3D 立體／2.5D 俯視地圖，14 種地圖模板、房間＋走廊佈局、可無限重複生成；新增 8 大職業欄：戰士／劍士／法師／聖導師／招喚師／弓箭手／槍手／砲手，每個職業各有 3 種專屬華麗特效與專屬音效；完整動作系統讓真實骨骼與程序化骨骼都補齊 10 組動作（待機／行走／跑步／斬擊／突刺／射擊／施法／轟炸／受擊／死亡）；「一條龍生成配套」改為職業主題式挑選 —— 一次抽一個主題（刀劍戰士／斧鎚戰士／弓箭手／法師／槍手／砲手／亡靈怪物／野獸／元素法師），人物、專屬特效、專屬音效、骨骼動作四項都從同一主題的候選池挑，四項一定互相呼應；並新增「▶ 預覽整套」按鈕，一次演出人物＋骨骼動作＋技能特效＋技能音效。素材庫已擴充到 5,182 個真實 GLB（新增 132 個有真實骨骼的角色與裝備），其中 927 個模型自帶骨骼綁定與原始動畫；其餘 4,255 個在載入時會自動程序化骨架化 —— 沿主軸切段生成骨骼鏈，並附帶待機／行走／攻擊揮舞／受擊／死亡 5 組動作，因此每個類別（人物、怪物、BOSS、坐騎、武器、特效）都有 80 個以上可播放動作的素材。（Sword Swing／Burning arrow／Summoning Spell／Ion Cannon Blast／Liquid Gun…）；音效庫已依長度重整分類 —— 攻擊音效最長 8 秒、技能與怪物 12 秒，長素材歸入 BOSS 與背景音樂。每種都有各自的粒子運動語言並可疊加光暈環與光束柱，特效框的左右箭頭可逐一走完全部 50 種。"
                        "X Bot 戰鬥人形 7 組動畫、Soldier 現代戰士、暴龍 29 根骨骼 6 組動畫、"
                        "狼 51 根骨骼 12 組動畫、海豚游泳、狐狸、火烈鳥、奔跑馬匹…"
                        "全部帶真實骨骼與動畫，不再使用程序化生成的 Q 版人物。"
                        "分類頁籤改為圖示卡片式排列，預覽視窗可用左右箭頭或 ← → 鍵切換模型，"
                        "支援跨分類搜尋與分頁瀏覽，依模型實際高度自動正規化尺度與打光，"
                        "可切換顯示骨架、逐材質上色，匯出的 .glb 完整保留骨架與動畫。"
                        "素材庫另外分成兩個大區：「🦴 有骨架」795 個——"
                        "逐一掃描 6,891 個候選 GLB 的 skin、joint 與 animation clip 篩出，"
                        "其中人物 155 個、怪物 543 個、BOSS 67 個；"
                        "「📦 3D 素材」4,255 個為純靜態網格。"
                        "每張素材卡都標示是否有骨架，載入前就能知道模型會不會動；"
                        "頂部另有版本標記方便確認已更新到最新版。"
                        "另新增「音效選單」：600 個 CC0 音效分五類——攻擊音效、技能施放音效、"
                        "怪物音效、BOSS 音效、背景音樂，每類 120 個，點擊即試播，"
                        "背景音樂自動循環播放，支援搜尋與隨機試播。"
                        "「圖片複刻」分析結果列新增「✕ 取消」按鈕，"
                        "可一鍵清除分析結果、回到未上傳狀態再重新挑圖。"
                        "畫面底部新增攻擊演出區：隨機攻擊技能音效與隨機華麗特效兩框改為 1×1 垂直堆疊，"
                        "每框各自有左右箭頭可切換並即時顯示播放秒數"
                        "（600 個 CC0 音效的長度已事先量測寫入資料庫，離線版也顯示得出來）；"
                        "另新增「一條龍服務」一欄——按一次「一條龍生成配套」就隨機配好"
                        "人物（限真正有真實骨骼者）＋骨骼動作＋技能外觀特效＋攻擊音效並立即一起演出，"
                        "四項都能用左右箭頭依喜好單獨更換；"
                        "「一鍵打包下載」會存成 ZIP，內含 manifest.json 完整設定、人物 GLB 與攻擊音效 OGG。"
                        "左側 3D 預覽的模型同步縮小約一半（相機拉遠、取景目標上抬讓模型視覺置中），"
                        "手機上預覽框再縮小一半（畫布 227px → 96px、說明列隱藏、"
                        "兩個攻擊框改左右並排排在畫面下方不再遮擋模型），"
                        "取景演算法改用實際頂點取樣，讓模型在小框裡依然完整清晰。",
                "tech": ["Three.js", "5,050 個真實 GLB", "八類分類", "骨架分區", "600 個 CC0 音效", "3D 預覽縮圖", "骨骼動畫", "圖像轉 3D", "一條龍配套生成", "ZIP 一鍵打包", "50 種技能特效", "8 大武器流派", "程序化骨架", "主題式一條龍", "8 大職業專屬特效"],
                "href": "https://sukmff-oss.github.io/games/glb-studio-v2.html",
                "link": "🧍 開啟網路版",
                "shot": "glb-studio-v2",
            },
            {
                "icon": "📦", "name": "3D模型工坊 v2 · 離線版",
                "date": "2026/12/25",
                "desc": "完全離線版本：23 款精選真實模型已內嵌在單一檔案中，沒有網路也能直接載入並播放真實動畫——"
                        "包含人形骨架、CesiumMan 行走人物、方塊騎士、方塊法師、HVGirl Mixamo 角色、"
                        "暴龍（29 根骨骼 6 組動畫）、狼（51 根骨骼 12 組動畫）、海豚（游泳動畫）、"
                        "狐狸、火烈鳥、鷺鷥、馬、冷藏車、岩石、樹幹、圍籬…；"
                        "其餘 5,027 筆素材在卡片上標示「需連線」。同樣支援八類分類、跨分類搜尋、"
                        "骨架顯示、逐材質上色與 .glb 匯出。"
                        "同樣支援底部攻擊演出區（音效／特效兩框各自左右箭頭切換並顯示播放秒數）、"
                        "「一條龍服務」隨機配套生成（人物＋骨骼動作＋技能特效＋攻擊音效，四項可單獨更換）"
                        "與「一鍵打包下載」ZIP 存檔；"
                        "左側 3D 預覽模型同步縮小約一半，手機上預覽框再縮小一半。",
                "tech": ["完全離線", "23 款內嵌", "八類分類", "Three.js", "手機橫向", "一條龍配套生成", "ZIP 一鍵打包"],
                "href": "https://sukmff-oss.github.io/games/glb-studio-v2-offline.html",
                "link": "📦 開啟離線版",
                "shot": "glb-studio-v2-offline",
            },
            {
                "icon": "🧍", "name": "3D模型工坊（v1 舊版）",
                "date": "2026/12/25",
                "desc": "3D 模型生成與著色工具：人物／怪物／BOSS／座騎／裝備／武器六大類"
                        "隨機生成，尺寸與胖瘦自由調整並匯出 .glb；上傳一張圖片即可去背取完整"
                        "輪廓（含分離的武器、翅膀、配件）、量測寬高比、逐格取色保留眼睛／角／"
                        "花紋等細節，生成正面輪廓與顏色對應原圖的立體模型，"
                        "人物／怪物／BOSS 可切分頭手腳並附帶動作。",
                "tech": ["Three.js", "WebGL", "GLB", "圖像轉 3D"],
                "href": "https://sukmff-oss.github.io/games/glb-studio.html",
                "link": "🧍 開啟舊版工坊",
                "shot": "glb-studio",
            },
            {
                "icon": "💰", "name": "存錢發大財",
                "date": "2026/04/11",
                "desc": "3D 精美版存錢遊戲，30% 中獎率、額外獎金 10%、硬幣噴發特效，手機 PC 雙支援。",
                "tech": ["HTML5", "CSS 動畫", "3D 硬幣特效"],
                "href": "https://sukmff-oss.github.io/heart-reward-system/",
                "link": "🔗 開始存錢",
                "shot": "savings",
            },
        ],
    },
]


def fetch():
    """All data is static -> no network needed."""
    return {"categories": CATEGORIES}


def _card(p):
    shot = p.get("shot")
    if shot:
        # 不要用 loading="lazy"：截圖是 base64 data URI，Chrome 對
        # data URI + lazy 的組合會卡住不載入（圖片在視窗內也一樣），
        # 結果是研發中心所有卡片都沒有畫面。改用 eager 直接載入。
        shot_html = (
            '<div class="rd-shot"><img src="%s" alt="%s 畫面" decoding="async"></div>'
            % (_shot_data_uri(shot + ".jpg"), p.get("name", ""))
        )
    else:
        # 沒有截圖（例如 APK）-> 用大圖示佔位
        shot_html = (
            '<div class="rd-shot rd-shot-none"><span class="rd-shot-icon">%s</span></div>'
            % p.get("icon", "🧩")
        )

    tags = "".join('<span class="rd-tech-tag">%s</span>' % t for t in p.get("tech", []))
    return (
        '<div class="rd-card rd-card-shot">\n'
        '  %s\n'
        '  <div class="rd-card-header">\n'
        '    <span class="rd-icon">%s</span>\n'
        '    <span class="rd-status rd-status-live">已發布</span>\n'
        '  </div>\n'
        '  <div class="rd-card-name">%s</div>\n'
        '  <div class="rd-card-desc">%s</div>\n'
        '  <div class="rd-card-tech">%s</div>\n'
        '  <div class="rd-card-foot">\n'
        '    <div class="rd-card-links"><a class="rd-link" href="%s" target="_blank" rel="noopener noreferrer">%s ↗</a></div>\n'
        '    <div class="rd-card-date">%s</div>\n'
        '  </div>\n'
        '</div>'
        % (shot_html, p.get("icon", "🧩"), p.get("name", ""),
           p.get("desc", ""), tags, p.get("href", "#"), p.get("link", "開始"),
           p.get("date", ""))
    )


def render(data):
    cats = (data or {}).get("categories") or CATEGORIES
    if not cats:
        return '<div class="alert-o">⚠️ 研發中心資料未載入</div>'

    out = []
    for cat in cats:
        out.append('<div class="rd-cat-label">%s</div>' % cat.get("label", ""))
        for p in cat.get("projects", []):
            out.append(_card(p))
    return "".join(out)
