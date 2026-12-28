#!/usr/bin/env python3
"""扶桑投资并购平台静态站生成器：改 projects 数据后运行，生成 index.html（简）与 tw.html（繁）。"""
import json, html

# 项目数据：匿名概要，财务为卖方申报口径。字段：id, 行业, 地区, 年收, 利益, 价格, 亮点（简/繁）
PROJECTS = [
 dict(listed="2026-12-23", id="P01", ind=("建设服务","建設服務"), region=("东京","東京"),
      title=("建设外包事业","建設外包事業"), rev="约4亿日元", profit="调整后营业利益约4,000万日元",
      price="2亿日元以上", note=("向大型建材、住宅设备企业及总包持续接单，多技能人才机动配置，净现金约2,000万日元。后继无人转让。",
                               "向大型建材、住宅設備企業及總承包商持續接單，多技能人才機動配置，淨現金約2,000萬日圓。後繼無人轉讓。")),
 dict(listed="2026-12-23", id="P02", ind=("人材服务","人材服務"), region=("东京","東京"),
      title=("人材外包与创作者支援","人材外包與創作者支援"), rev="约2.5亿日元", profit="营业利益3,200万日元以上",
      price="约1.2亿日元", note=("呼叫中心、活动与客服人材外包为主业，兼营主播选角与影视音乐制作，生成AI培训扩张中。",
                               "客服中心、活動與客服人材外包為主業，兼營主播選角與影視音樂製作，生成AI培訓擴張中。")),
 dict(listed="2026-12-23", id="P03", ind=("人材服务","人材服務"), region=("关东/关西","關東/關西"),
      title=("年轻人材介绍与后台支援（2社）","年輕人材介紹與後台支援（2社）"), rev="预计约2亿日元", profit="实态营业利益预计约3,600万日元",
      price="1.5亿日元", note=("即战力专业人材支援与招聘代行，实质无借金，主要役员可继续任职或顾问2年。",
                               "即戰力專業人材支援與招聘代行，實質無借金，主要役員可繼續任職或顧問2年。")),
 dict(listed="2026-12-23", id="P04", ind=("游戏开发","遊戲開發"), region=("东京","東京"),
      title=("游戏开发公司","遊戲開發公司"), rev="2亿–3亿日元", profit="营业利益2,000万–5,000万日元",
      price="1亿日元", note=("企划到开发一站式，大型游戏厂商为主要客户，员工20–49名。后继无人，寻求资本与海外展开。",
                               "企劃到開發一站式，大型遊戲廠商為主要客戶，員工20–49名。後繼無人，尋求資本與海外展開。")),
 dict(listed="2026-12-23", id="P05", ind=("建设咨询","建設諮詢"), region=("北海道","北海道"),
      title=("建设咨询公司","建設諮詢公司"), rev="约1.1亿日元", profit="修正后营业利益约3,000万日元",
      price="2亿日元以上", note=("营收100%来自官公厅，年约20件持续受注，技术士与一级建筑士在籍，时价纯资产约1.7亿日元。",
                               "營收100%來自官公廳，年約20件持續受注，技術士與一級建築士在籍，時價淨資產約1.7億日圓。")),
 dict(listed="2026-12-23", id="P06", ind=("不动产服务","不動產服務"), region=("关西","關西"),
      title=("面向中国留学生的租赁仲介","面向中國留學生的租賃仲介"), rev="约6,200万日元（增长中）", profit="营业利益约1,300万日元",
      price="5,000万日元", note=("中国SNS集客、广告费近乎为零，中国员工在籍，物件拍摄到成约一贯对应。与中国渠道协同性强。",
                               "中國SNS集客、廣告費近乎為零，中國員工在籍，物件拍攝到成約一貫對應。與中國渠道協同性強。")),
 dict(listed="2026-12-23", id="P07", ind=("检查检测","檢查檢測"), region=("关东","關東"),
      title=("建筑设备检查企业","建築設備檢查企業"), rev="2亿–3亿日元", profit="营业利益2,000万–5,000万日元",
      price="1.9亿日元", note=("建筑设备定期检查与特殊建筑物调查，法定点检刚性需求，员工以30–40代为主，业历20年以上。",
                               "建築設備定期檢查與特殊建築物調查，法定點檢剛性需求，員工以30–40代為主，業歷20年以上。")),
 dict(listed="2026-12-23", id="P08", ind=("内容制作","內容製作"), region=("关东","關東"),
      title=("映像与CG内容制作公司","映像與CG內容製作公司"), rev="10亿–20亿日元", profit="营业利益2,000万–5,000万日元",
      price="1.7亿日元", note=("长期为主要电视台制作节目，员工50–99名，企划到交付一贯体制，Web视频与企业映像扩张中。",
                               "長期為主要電視台製作節目，員工50–99名，企劃到交付一貫體制，Web影片與企業映像擴張中。")),
 dict(listed="2026-12-23", id="P09", ind=("物流运输","物流運輸"), region=("京都","京都"),
      title=("运输公司","運輸公司"), rev="1亿–1.5亿日元", profit="营业利益1,000万–2,000万日元",
      price="1.2亿日元", note=("一般货物汽车运输许可，关西主要区域通达性好，车型多样，纯资产5,000万–1亿日元。后继无人。",
                               "一般貨物汽車運輸許可，關西主要區域通達性好，車型多樣，淨資產5,000萬–1億日圓。後繼無人。")),
 dict(listed="2026-12-23", id="P10", ind=("医疗健康","醫療健康"), region=("大阪","大阪"),
      title=("整形外科与康复诊所","整形外科與復健診所"), rev="约6,000万日元", profit="实态利益约800万日元",
      price="3,500万日元", note=("无借金经营，日均患者约60名，车站步行圈立地，电子病历与诊疗设备已更新。",
                               "無借金經營，日均患者約60名，車站步行圈立地，電子病歷與診療設備已更新。")),
 dict(listed="2026-12-23", id="P11", ind=("教育培训","教育培訓"), region=("大阪","大阪"),
      title=("美容资格学校（全国FC展开）","美容資格學校（全國FC展開）"), rev="1亿–2亿日元", profit="无借金经营",
      price="1.5亿日元", note=("美容系资格学校运营公司，全国加盟展开中，品牌与课程体系可复制。",
                               "美容系資格學校運營公司，全國加盟展開中，品牌與課程體系可複製。")),
 dict(listed="2026-12-23", id="P12", ind=("食品制造","食品製造"), region=("山口","山口"),
      title=("蛋糕与洋菓子制造销售","蛋糕與洋菓子製造銷售"), rev="1亿–2亿日元", profit="业历20年以上",
      price="6,000万日元", note=("自社店铺，车站步行5分，地方知名度与稳定客群。",
                               "自社店鋪，車站步行5分，地方知名度與穩定客群。")),
 dict(listed="2026-12-23", id="P13", ind=("物流仓储","物流倉儲"), region=("关东","關東"),
      title=("保税仓储与出口货运包装","保稅倉儲與出口貨運包裝"), rev="2亿–3亿日元", profit="调整空间大",
      price="3,000万日元", note=("保税仓库许可门槛高，与跨境贸易直接相关，适合有中国货源与渠道的投资家接手改善。",
                               "保稅倉庫許可門檻高，與跨境貿易直接相關，適合有中國貨源與渠道的投資家接手改善。")),
 dict(listed="2026-12-23", id="P14", ind=("汽车租赁","汽車租賃"), region=("冲绳/东海","沖繩/東海"),
      title=("租车事业","租車事業"), rev="1亿–2亿日元", profit="营业利益2,000万–5,000万日元",
      price="1.2亿日元", note=("财务健康，旅游与商务租赁需求稳定，可与入境旅游业务协同。",
                               "財務健康，旅遊與商務租賃需求穩定，可與入境旅遊業務協同。")),
 dict(listed="2026-12-23", id="P15", ind=("介護服务","介護服務"), region=("三重","三重"),
      title=("综合介護事业（集团之家等）","綜合介護事業（團體家屋等）"), rev="3亿–5亿日元", profit="修正EBITDA 7,000万日元以上",
      price="1.5亿日元", note=("许可型介護资产，含集团之家等复数事业，规模与收益倍数具吸引力。财务为卖方申报。",
                               "許可型介護資產，含團體家屋等複數事業，規模與收益倍數具吸引力。財務為賣方申報。")),
 dict(listed="2026-12-23", id="P16", ind=("健康机器制造","健康機器製造"), region=("四国","四國"),
      title=("健康机器制造与销售","健康機器製造與銷售"), rev="2亿–3亿日元", profit="产品粗利率70%以上",
      price="2亿日元", note=("高粗利制造型企业，自有产品制造与销售一体。财务为卖方申报。",
                               "高毛利製造型企業，自有產品製造與銷售一體。財務為賣方申報。")),
 dict(listed="2026-12-23", id="P17", ind=("福祉服务","福祉服務"), region=("群马","群馬"),
      title=("共同生活援助与就劳支援事业","共同生活援助與就勞支援事業"), rev="1亿–2亿日元", profit="安定黑字·高稼働率",
      price="700万日元", note=("共同生活援助、就劳支援B型等复数事业，事业让渡形式。财务为卖方申报，承继条件一对一确认。",
                               "共同生活援助、就勞支援B型等複數事業，事業讓渡形式。財務為賣方申報，承繼條件一對一確認。")),
 dict(listed="2026-12-23", id="P18", ind=("住宅建筑","住宅建築"), region=("东北","東北"),
      title=("地域密着型住宅建筑企业","地域密著型住宅建築企業"), rev="1亿–2亿日元", profit="业历25年以上",
      price="4,000万日元", note=("深耕本地市场25年以上的住宅建筑企业，要价相对年收低。财务为卖方申报。",
                               "深耕本地市場25年以上的住宅建築企業，要價相對年營收低。財務為賣方申報。")),
 dict(listed="2026-12-23", id="P19", ind=("土木工事","土木工事"), region=("岐阜","岐阜"),
      title=("公共土木與水壩維護管理","公共土木與水壩維護管理"), rev="1億–2億日元", profit="營業利益300萬–500萬日元",
      price="2.5億日元", note=("官公廳砂防、道路、河川維護與大型集團水電站年約，維護管理約占營收六成，員工全員年資10年以上。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P20", ind=("零售","零售"), region=("東海","東海"),
      title=("快閃店事業（無庫存無店鋪）","快閃店事業（無庫存無店鋪）"), rev="約1.4億日元", profit="營業利益約1,500萬日元",
      price="3,800萬日元", note=("全國商業設施出店，無庫存無固定店鋪，輕資產運營。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P21", ind=("住宿","住宿"), region=("東日本","東日本"),
      title=("老字號旅館","老字號旅館"), rev="1億–2億日元", profit="營業利益500萬–1,000萬日元",
      price="2.5億日元", note=("老字號旅館正常運營，後繼無人轉讓。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P22", ind=("內容製作","內容製作"), region=("東京","東京"),
      title=("動畫背景製作公司","動畫背景製作公司"), rev="1億–2億日元", profit="營業利益500萬–1,000萬日元",
      price="5,000萬日元", note=("動畫背景製作，製作訂單穩定，參考價格約年營收0.3–0.5倍。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P23", ind=("零售","零售"), region=("奈良","奈良"),
      title=("買取加盟店（大型設施內）","買取加盟店（大型設施內）"), rev="1億–2億日元", profit="事業利益約5,800萬日元（賣方口徑）",
      price="9,000萬日元", note=("大型商業設施集客，買取後批發渠道自由。財務為賣方申報，利益口徑需核實。",)*2),
 dict(listed="2026-12-23", id="P24", ind=("食品製造","食品製造"), region=("九州","九州"),
      title=("甜點加盟事業","甜點加盟事業"), rev="1億–2億日元", profit="營業利益1,000萬–2,000萬日元",
      price="9,000萬日元", note=("加盟品牌甜點多店運營，利益穩定，尋求資本擴大。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P25", ind=("電商零售","電商零售"), region=("日本","日本"),
      title=("EC寢具與家居品牌","EC寢具與家居品牌"), rev="2億–3億日元", profit="營業利益500萬–1,000萬日元",
      price="5,000萬日元", note=("自有EC寢具品牌。注意有金融借入，承接條件需核實。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P26", ind=("批發","批發"), region=("日本","日本"),
      title=("包裝資材批發銷售","包裝資材批發銷售"), rev="2億–3億日元", profit="小幅虧損",
      price="1,700萬日元", note=("包裝材料穩定客戶群，參考價格低。注意有金融借入需核實。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P27", ind=("IT服務","IT服務"), region=("東京","東京"),
      title=("SES系統工程服務","SES系統工程服務"), rev="2億–3億日元", profit="營業利益2,000萬–5,000萬日元",
      price="2.2億日元", note=("工程師派遣穩定，利益率高。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P28", ind=("醫療介護","醫療介護"), region=("和歌山","和歌山"),
      title=("訪問看護站","訪問看護站"), rev="1億–2億日元", profit="營業利益2,000萬–5,000萬日元",
      price="1.6億日元", note=("訪問看護牌照型事業，利益率突出。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P29", ind=("醫療介護","醫療介護"), region=("兵庫","兵庫"),
      title=("牙科醫院（醫療法人）","牙科醫院（醫療法人）"), rev="約1.5億日元", profit="營業利益1,000萬–2,000萬日元",
      price="2億日元", note=("牙科穩定患者基礎，後繼無人。買方資格需確認。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P30", ind=("物流運輸","物流運輸"), region=("京都","京都"),
      title=("運送公司（京都北部）","運送公司（京都北部）"), rev="2億–3億日元", profit="營業利益300萬–500萬日元",
      price="5,000萬日元", note=("運輸許可、車輛與客戶基礎，參考價格低。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P31", ind=("零售","零售"), region=("群馬","群馬"),
      title=("加油站運營","加油站運營"), rev="1億–2億日元", profit="營業利益500萬–1,000萬日元",
      price="5,000萬日元", note=("加油站牌照型，地域剛性需求。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P32", ind=("製造業","製造業"), region=("大阪","大阪"),
      title=("鋼材表面處理與加工","鋼材表面處理與加工"), rev="5億–10億日元", profit="營業利益2,000萬–5,000萬日元",
      price="2.1億日元", note=("鋼材表面處理技術與穩定工業客戶，本批規模最大。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P33", ind=("福祉服務","福祉服務"), region=("愛知","愛知"),
      title=("障礙福祉服務（多事業所）","障礙福祉服務（多事業所）"), rev="1億–2億日元", profit="營業利益1,000萬–2,000萬日元",
      price="2.2億日元", note=("多事業所障礙福祉，牌照型事業。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P34", ind=("食品製造","食品製造"), region=("埼玉","埼玉"),
      title=("製麵與麵類製造","製麵與麵類製造"), rev="2億–3億日元", profit="小幅虧損",
      price="1.5億日元", note=("製麵工廠與批發客戶。借入規模需核實。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P35", ind=("醫療介護","醫療介護"), region=("愛知","愛知"),
      title=("調劑藥局","調劑藥局"), rev="5,000萬日元以上", profit="營業利益為正",
      price="3億日元以內", note=("調劑藥局牌照型，處方穩定。借入需核實。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P36", ind=("食品批發","食品批發"), region=("日本","日本"),
      title=("雞蛋批發銷售","雞蛋批發銷售"), rev="1億日元以上", profit="營業利益為正",
      price="3億日元以內", note=("雞蛋批發，流通客戶穩定。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P37", ind=("汽車服務","汽車服務"), region=("東北","東北"),
      title=("汽車整備工廠","汽車整備工廠"), rev="1億日元以上", profit="營業利益為正",
      price="3億日元以內", note=("整備認證、設備與地域客戶。財務為賣方申報。",)*2),
 dict(listed="2026-12-23", id="P38", ind=("建設服務","建設服務"), region=("東海","東海"),
      title=("造園與綠化工程","造園與綠化工程"), rev="1億日元以上", profit="營業利益為正",
      price="3億日元以內", note=("造園施工與維護客戶。借入需核實。財務為賣方申報。",)*2),
 dict(listed="2026-12-24", id="P39", ind=("住宅建築","住宅建築"), region=("關東","關東"),
      title=("設計與住宅性能見長的住宅建築企業","設計與住宅性能見長的住宅建築企業"), rev="2億–3億日元", profit="營業利益需核實",
      price="3,500萬日元", note=("以設計與住宅性能為強項，複數品牌展開，具收益基礎。要價相對年營收低，營業利益與淨資產需核實。財務為賣方申報。",)*2),
 dict(listed="2026-12-25", id="P40", ind=("解體工事","解體工事"), region=("東海","東海"),
      title=("解體工事與產業廢棄物收集運搬","解體工事與產業廢棄物收集運搬"), rev="5億–7.5億日圓", profit="營業利益2,500萬–5,000萬日圓",
      price="1億–2.5億日圓", note=("許可型解體工事與產業廢棄物收集運搬，地域密著，員工約20–49名。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P41", ind=("介護服務","介護服務"), region=("甲信越・北陸","甲信越・北陸"),
      title=("綜合介護事業（日間照護・短期入住・上門服務）","綜合介護事業（日間照護・短期入住・上門服務）"), rev="3億–5億日圓", profit="營業利益1,000萬–2,000萬日圓",
      price="1億日圓", note=("後繼無人，員工可自運營；賣方稱修正後EBITDA逾1億日圓，與營業利益口徑差距大，需核實。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P42", ind=("調劑藥局","調劑藥局"), region=("橫濱","橫濱"),
      title=("老字號調劑藥局（綜合醫院附近）","老字號調劑藥局（綜合醫院附近）"), rev="1億–2億日圓", profit="營業利益500萬–1,000萬日圓",
      price="1,000萬日圓", note=("許可型事業，處方來源穩定；降價後參考價格約為營業利益1–2倍。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P43", ind=("零售","零售"), region=("大阪","大阪"),
      title=("女士服裝品牌（自有EC）","女士服裝品牌（自有EC）"), rev="1億–2億日圓", profit="營業利益300萬–500萬日圓",
      price="1,000萬日圓", note=("20年以上品牌，自有EC與百貨快閃銷售；利潤率較薄。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P44", ind=("健身服務","健身服務"), region=("東京","東京"),
      title=("女性專用骨格調整私教健身房（2店）","女性專用骨格調整私教健身房（2店）"), rev="5,000萬–1億日圓", profit="營業利益500萬–1,000萬日圓",
      price="500萬日圓", note=("參考價格大幅下調；債務、租約與員工承繼條件需核實。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P45", ind=("醫療介護","醫療介護"), region=("高知","高知"),
      title=("內科・外科・胃腸科診所（無借金）","內科・外科・胃腸科診所（無借金）"), rev="1億–2億日圓", profit="修正後醫業利益4,000萬日圓以上",
      price="1.5億日圓", note=("許可型地域醫療基盤，無借金經營；參考價格約為修正後利益3.8倍以內。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P46", ind=("教育培訓","教育培訓"), region=("九州・沖繩","九州・沖繩"),
      title=("高收益投資專門學校","高收益投資專門學校"), rev="5,000萬–1億日圓", profit="實態營業利益率51.7%（賣方申報）",
      price="1億日圓", note=("高利益率教育事業；利益口徑與持續性需核實。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P47", ind=("設備工事","設備工事"), region=("茨城","茨城"),
      title=("持有專利技術的設備工事企業","持有專利技術的設備工事企業"), rev="1億–2億日圓", profit="營業利益需核實",
      price="4,500萬日圓", note=("專利技術與多樣工事經驗，要價相對年營收低；營業利益與淨資產需核實。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P48", ind=("介護服務","介護服務"), region=("北海道","北海道"),
      title=("認知症照護見長的介護事業","認知症照護見長的介護事業"), rev="3億–5億日圓", profit="營業利益需核實",
      price="1.3億日圓", note=("主要都市據點，稼働率九成以上，認知症照護具強項；營業利益與淨資產需核實。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P49", ind=("食品批發","食品批發"), region=("愛媛","愛媛"),
      title=("柑橘專門批發與料理人御用超市","柑橘專門批發與料理人御用超市"), rev="10億–20億日圓", profit="營業利益需核實",
      price="1.5億日圓", note=("高度保管技術支撐柑橘專門批發，併同料理人客群超市；營業利益與淨資產需核實。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P50", ind=("批發","批發"), region=("東海","東海"),
      title=("螺栓螺母等專門商社","螺栓螺母等專門商社"), rev="3億–5億日圓", profit="營業利益需核實",
      price="1.25億日圓", note=("與大型製造業具交易基盤的專門商社；營業利益與淨資產需核實。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-25", id="P51", ind=("餐飲服務","餐飲服務"), region=("靜岡","靜岡"),
      title=("好立地炸豬排專門店（2店）","好立地炸豬排專門店（2店）"), rev="1億–2億日圓", profit="進行期年化營業利益約440萬日圓",
      price="1,500萬日圓", note=("前期虧損，進行期收益大幅改善並轉黑；黑字持續性需核實。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-26", id="P52", ind=("物流运输","物流運輸"), region=("关西","關西"),
      title=("精密机械运输公司（保有约1,000坪用地）","精密機械運輸公司（保有約1,000坪用地）"), rev="3亿–5亿日元", profit="营业利益500万–1,000万日元",
      price="2,500万日元", note=("精密机械运输为强项，主要客户为上市制造商，保有约1,000坪事业用地，员工约30名。后继无人转让；利润率与净资产需核实。财务为卖方申报，未验证。",
                               "精密機械運輸為強項，主要客戶為上市製造商，保有約1,000坪事業用地，員工約30名。後繼無人轉讓；利潤率與淨資產需核實。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-26", id="P53", ind=("调剂药局","調劑藥局"), region=("福冈","福岡"),
      title=("固定资产账面价值即可承接的调剂药局（1店）","固定資產帳面價值即可承接的調劑藥局（1店）"), rev="5,000万–1亿日元", profit="营业利益500万–1,000万日元",
      price="2,500万日元", note=("北九州地区1店，处方集中率约70%、多处方来源，转让对价仅固定资产账面价值；员工不承接，需自备药剂师配置，净资产需核实。财务为卖方申报，未验证。",
                               "北九州地區1店，處方集中率約70%、多處方來源，轉讓對價僅固定資產帳面價值；員工不承接，需自備藥劑師配置，淨資產需核實。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-26", id="P54", ind=("医疗健康","醫療健康"), region=("东京","東京"),
      title=("世田谷消化器内科诊所（医疗法人·出资持分有）","世田谷消化器內科診所（醫療法人・出資持分有）"), rev="约6,370万日元", profit="院长薪酬扣除前利益约2,080万日元",
      price="6,650万日元", note=("后继无人转让，含流动资产约4,200万日元，另有仲介费；内视镜检查室、诊疗圈良好。院长薪酬与净资产口径需核实。财务为卖方申报，未验证。",
                               "後繼無人轉讓，含流動資產約4,200萬日圓，另有仲介費；內視鏡檢查室、診療圈良好。院長薪酬與淨資產口徑需核實。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-26", id="P55", ind=("食品批发","食品批發"), region=("关东","關東"),
      title=("海外直采的业务用冷冻水产批发企业","海外直採的業務用冷凍水產批發企業"), rev="10亿–13亿日元", profit="修正后营业利益3,000万–4,500万日元",
      price="1亿日元", note=("后继无人转让，海外合作工厂直接进口冷冻水产，与上市食品批发、水产大手等大型食品企业有交易实绩；无自有工厂与仓库、轻资产运营。时价纯资产约8,000万–9,000万日元、净债务约5,000万日元需核实。财务为卖方申报，未验证。",
                               "後繼無人轉讓，海外合作工廠直接進口冷凍水產，與上市食品批發、水產大手等大型食品企業有交易實績；無自有工廠與倉庫、輕資產運營。時價純資產約8,000萬–9,000萬日圓、淨債務約5,000萬日圓需核實。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-26", id="P56", ind=("住宅建筑","住宅建築"), region=("京都","京都"),
      title=("财务良好的低成本定制住宅企业","財務良好的低成本定制住宅企業"), rev="约10亿日元", profit="营业利益1,000万–2,000万日元（实态EBITDA约3,000万日元）",
      price="1.5亿日元", note=("关西地域密着型定制住宅，设计、施工管理与销售一贯体制，自社设计功能并受托他社设计业务；长年供应商关系带来高采购力，资产超过，代表者希望转让后继续任职。利润率偏薄需核实。财务为卖方申报，未验证。",
                               "關西地域密著型定制住宅，設計、施工管理與銷售一貫體制，自社設計功能並受託他社設計業務；長年供應商關係帶來高採購力，資產超過，代表者希望轉讓後繼續任職。利潤率偏薄需核實。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-26", id="P57", ind=("介護服务","介護服務"), region=("神奈川","神奈川"),
      title=("持续盈利的访问看护站","持續盈利的訪問看護站"), rev="约7,500万日元", profit="营业利益约1,300万日元",
      price="6,000万日元", note=("神奈川县西部访问看护事业，利用者100名以上、月访问600回以上、24小时对应体制，法人代表不参与现场、由现场员工运营。事业转让，人员或需补充、净资产需核实。财务为卖方申报，未验证。",
                               "神奈川縣西部訪問看護事業，利用者100名以上、月訪問600回以上、24小時對應體制，法人代表不參與現場、由現場員工運營。事業轉讓，人員或需補充、淨資產需核實。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-26", id="P58", ind=("调剂药局","調劑藥局"), region=("神奈川","神奈川"),
      title=("车站步行圈·门前诊所型调剂药局（1店）","車站步行圈・門前診所型調劑藥局（1店）"), rev="约7,200万日元", profit="修正后EBITDA约500万日元",
      price="2,000万日元", note=("神奈川县西部1店，车站步行圈立地、内科门前，年处方约6,200枚，地域支援加算取得中。事业转让，要价另加药品库存与仲介费；药剂师将撤出需自备配置。财务为卖方申报，未验证。",
                               "神奈川縣西部1店，車站步行圈立地、內科門前，年處方約6,200枚，地域支援加算取得中。事業轉讓，要價另加藥品庫存與仲介費；藥劑師將撤出需自備配置。財務為賣方申報，未驗證。"))
,
 dict(listed="2026-12-26", id="P59", ind=("制造業","製造業"), region=("東海","東海"),
      title=("廢棄物處理裝置製造銷售","廢棄物處理裝置製造銷售"), rev="1億–2億日元", profit="營業利益1,000萬–2,000萬日元",
      price="1.5億日元", note=("面向工廠的廢塑膠、廢油、食品廢棄物處理裝置製造銷售，與大型製造企業直接交易。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-26", id="P60", ind=("葬祭服務","葬祭服務"), region=("熊本","熊本"),
      title=("葬祭事業與靈車運送","葬祭事業與靈車運送"), rev="約6,000萬日元", profit="營業利益約1,445萬日元",
      price="1億500萬日元", note=("葬儀場1設施與靈車運送事業，經驗豐富員工在籍。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-26", id="P61", ind=("內容製作","內容製作"), region=("日本","日本"),
      title=("動畫製作公司","動畫製作公司"), rev="1億–2億日元", profit="營業利益500萬–1,000萬日元",
      price="5,000萬日元", note=("擁有知名動畫製作實績多數，製作體制與業界網絡完整。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-26", id="P62", ind=("生活服務","生活服務"), region=("三大都市圈","三大都市圈"),
      title=("自助洗衣8店（無人運營）","自助洗衣8店（無人運營）"), rev="5,000萬–1億日元", profit="營業利益1,000萬–2,000萬日元",
      price="1.3億日元", note=("三大都市圈8店舗無人運營、加盟委託模式，營收成長中。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-26", id="P63", ind=("食品批发","食品批發"), region=("东京","東京"),
      title=("1人运营·利益约1亿的业务用精米批发事业","1人運營・利益約1億的業務用精米批發事業"), rev="5亿日元超（前期4亿日元超）", profit="利益约1亿日元（事业主报酬扣除前）",
      price="竞标制（LOI提示后决定，参考价未公开）", note=("向配食、外食连锁等法人客户批发业务用精米，精米、保管、配送、受注全部外包，无自有设备与员工，1人可远程运营，固定费年500万日元以下、无借入金；与含上市公司在内的法人客户月次持续交易，新增外食连锁交易开始中。个人事业，数值基于管理台账与银行明细，客户与采购关系承继需核实。财务为卖方申报，未验证。",
                               "向配食、外食連鎖等法人客戶批發業務用精米，精米、保管、配送、受注全部外包，無自有設備與員工，1人可遠程運營，固定費年500萬日圓以下、無借入金；與含上市公司在內的法人客戶月次持續交易，新增外食連鎖交易開始中。個人事業，數值基於管理台帳與銀行明細，客戶與採購關係承繼需核實。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-26", id="P64", ind=("美容服务","美容服務"), region=("九州・冲绳","九州・沖繩"),
      title=("全国展开的美容机器租赁＋自营美容沙龙","全國展開的美容機器租賃＋自營美容沙龍"), rev="約7.9億日圓", profit="營業利益約9,000萬日圓（EBITDA約1億日圓）",
      price="約2億日圓", note=("以美容机器租赁为核心、国内全域展开，并自营多家美容沙龙，员工10–15名，纯资产约2亿日元（账面）；后继无人，条件为连带保证解除、全员继续雇用及待遇维持。财务为卖方申报，未验证。",
                               "以美容機器租賃為核心、國內全域展開，並自營多家美容沙龍，員工10–15名，純資產約2億日圓（帳面）；後繼無人，條件為連帶保證解除、全員繼續雇用及待遇維持。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-27", id="P65", ind=("物流运输","物流運輸"), region=("新潟","新潟"),
      title=("业绩扩大中的一般货运＋驾驶代行公司","業績擴大中的一般貨運＋駕駛代行公司"), rev="2億–3億日圓", profit="未公開（需核實）",
      price="1.1億日圓", note=("一般货物汽车运送业与汽车驾驶代行业并营，业绩扩大中；营业利益与纯资产未公开，需核实后判断倍数。财务为卖方申报，未验证。",
                               "一般貨物汽車運送業與汽車駕駛代行業並營，業績擴大中；營業利益與純資產未公開，需核實後判斷倍數。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-27", id="P66", ind=("租赁服务","租賃服務"), region=("关东","關東"),
      title=("3期增收的自行车相关租赁·设置维护事业","3期增收的自行車相關租賃・設置維護事業"), rev="2億–3億日圓", profit="未公開（需核實）",
      price="2億日圓", note=("自行车相关租赁与设置保守维护，连续3期增收、今期亦预计增收，纯资产1.5亿日元超；营业利益未公开，需核实。财务为卖方申报，未验证。",
                               "自行車相關租賃與設置保守維護，連續3期增收、今期亦預計增收，純資產1.5億日圓超；營業利益未公開，需核實。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-27", id="P67", ind=("食品制造","食品製造"), region=("东海·甲信越","東海・甲信越"),
      title=("与大手交易多数的漬物メーカー","與大手交易多數的漬物メーカー"), rev="2億–3億日圓", profit="未公開（需核實）",
      price="3,000萬日圓", note=("东海·甲信越地方的漬物·惣菜制造，与大手交易多数，要价相对年收低；营业利益、纯资产与借入未公开，需核实低价原因。财务为卖方申报，未验证。",
                               "東海・甲信越地方的漬物・惣菜製造，與大手交易多數，要價相對年收低；營業利益、純資產與借入未公開，需核實低價原因。財務為賣方申報，未驗證。")),
 dict(listed="2026-12-27", id="P68", ind=('土木工事', '土木工事'), region=('东海', '東海'),
      title=('EBITDA5,000万超的鳶·土工工事业', 'EBITDA5,000萬超的鳶・土工工事業'), rev="3億–5億日圓", profit="營業利益2,000萬–5,000萬日圓",
      price="2.5億日圓", note=('重仮設与土木基础工事施工，EBITDA5,000万日元超，要价约EBITDA5倍内；纯资产未公开，需核实。财务为卖方申报，未验证。', '重假設與土木基礎工事施工，EBITDA5,000萬日圓超，要價約EBITDA5倍內；純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P69", ind=('调剂药局', '調劑藥局'), region=('静冈', '靜岡'),
      title=('约20年调剂药局·人气诊所门前', '約20年調劑藥局・人氣診所門前'), rev="5,000萬–1億日圓", profit="營業利益1,000萬–2,000萬日圓",
      price="3,000萬日圓", note=('经营约20年，位于多位医生在籍的人气诊所门前，技术料月240万日元，要价约营业利益1.5–3倍；纯资产未公开，需核实。财务为卖方申报，未验证。', '經營約20年，位於多位醫生在籍的人氣診所門前，技術料月240萬日圓，要價約營業利益1.5–3倍；純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P70", ind=('食品批发', '食品批發'), region=('东海', '東海'),
      title=('中部·东海老舗米谷批发', '中部・東海老舗米穀批發'), rev="2億–3億日圓", profit="營業利益500萬–1,000萬日圓",
      price="500萬日圓", note=('中部·东海地区米谷批发老舗，要价仅500万日元、相对利益异常低，借入与纯资产需重点核实。财务为卖方申报，未验证。', '中部・東海地區米穀批發老舗，要價僅500萬日圓、相對利益異常低，借入與純資產需重點核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P71", ind=('餐饮服务', '餐飲服務'), region=('东京', '東京'),
      title=('都内23区韩国料理6店＋中央厨房', '都內23區韓國料理6店＋中央廚房'), rev="5億–10億日圓", profit="營業利益1億–2億日圓",
      price="3億日圓", note=('东京23区内6店铺加中央厨房，转让范围可商议，要价约营业利益1.5–3倍；纯资产未公开，需核实。财务为卖方申报，未验证。', '東京23區內6店舖加中央廚房，轉讓範圍可商議，要價約營業利益1.5–3倍；純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P72", ind=('电商零售', '電商零售'), region=('埼玉', '埼玉'),
      title=('业历约25年·高粗利纪念品EC', '業歷約25年・高粗利紀念品EC'), rev="5,000萬–1億日圓", profit="營業利益500萬–1,000萬日圓",
      price="1,200萬日圓", note=('年商6,000万日元超、日均500访问的高粗利纪念品EC，要价约营业利益1.2–2.4倍；纯资产未公开，需核实。财务为卖方申报，未验证。', '年商6,000萬日圓超、日均500訪問的高粗利紀念品EC，要價約營業利益1.2–2.4倍；純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P73", ind=('设备工事', '設備工事'), region=('东海', '東海'),
      title=('实态EBITDA6,000万超·业务用空调一贯对应', '實態EBITDA6,000萬超・業務用空調一貫對應'), rev="5億–10億日圓", profit="營業利益5,000萬–1億日圓",
      price="3.3億日圓", note=('业务用空调清洗·修理·工事一贯对应，实态EBITDA6,000万日元超，要价约营业利益3.3–6.6倍；纯资产未公开，需核实。财务为卖方申报，未验证。', '業務用空調清洗・修理・工事一貫對應，實態EBITDA6,000萬日圓超，要價約營業利益3.3–6.6倍；純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P74", ind=('电商零售', '電商零售'), region=('大阪', '大阪'),
      title=('SNS20万人超·越境服装EC', 'SNS20萬人超・越境服裝EC'), rev="2億–3億日圓", profit="營業利益1,000萬–2,000萬日圓",
      price="3,500萬日圓", note=('SNS粉丝20万人超、店主月稼働约30分钟的越境服装EC（标题称売上1.7亿日元），要价约营业利益1.8–3.5倍；纯资产未公开，需核实。财务为卖方申报，未验证。', 'SNS粉絲20萬人超、店主月稼働約30分鐘的越境服裝EC（標題稱売上1.7億日圓），要價約營業利益1.8–3.5倍；純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P75", ind=('批发', '批發'), region=('京都', '京都'),
      title=('持有海外メーカー独占代理权的输入卸', '持有海外メーカー獨占代理權的輸入卸'), rev="1億–2億日圓", profit="營業利益2,000萬–5,000萬日圓",
      price="9,400萬日圓", note=('嗜好品相关输入卸事业，持有海外制造商独占代理权，要价约营业利益1.9–4.7倍；纯资产未公开，需核实。财务为卖方申报，未验证。', '嗜好品相關輸入卸事業，持有海外製造商獨占代理權，要價約營業利益1.9–4.7倍；純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P76", ind=('物流运输', '物流運輸'), region=('东海', '東海'),
      title=('无借入的一般货运·修正后利益约1,731万', '無借入的一般貨運・修正後利益約1,731萬'), rev="5億–10億日圓", profit="營業利益300萬–500萬日圓（修正後約1,731萬日圓）",
      price="2,000萬日圓", note=('东海地方一般货运，无借入，修正后利益约1,731万日元，要价约修正后利益1.2倍；口径差与纯资产需核实。财务为卖方申报，未验证。', '東海地方一般貨運，無借入，修正後利益約1,731萬日圓，要價約修正後利益1.2倍；口徑差與純資產需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P77", ind=('调剂药局', '調劑藥局'), region=('山形', '山形'),
      title=('地域密着调剂药局·多店铺', '地域密著調劑藥局・多店舖'), rev="1億–2億日圓", profit="營業利益1,000萬–2,000萬日圓",
      price="4,500萬日圓", note=('山形县内多店铺展开的地域密着型保险调剂药局，要价约营业利益2.3–4.5倍；纯资产未公开，需核实。财务为卖方申报，未验证。', '山形縣內多店舖展開的地域密著型保險調劑藥局，要價約營業利益2.3–4.5倍；純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P78", ind=('调剂药局', '調劑藥局'), region=('兵库', '兵庫'),
      title=('好立地·安定经营的调剂药局', '好立地・安定經營的調劑藥局'), rev="1億–2億日圓", profit="營業利益500萬–1,000萬日圓",
      price="2,800萬日圓", note=('好立地、安定经营且有伸びしろ的调剂药局事业转让，要价约营业利益2.8–5.6倍；纯资产未公开，需核实。财务为卖方申报，未验证。', '好立地、安定經營且有成長空間的調劑藥局事業轉讓，要價約營業利益2.8–5.6倍；純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P79", ind=('调剂药局', '調劑藥局'), region=('广岛', '廣島'),
      title=('高技术料调剂药局·部分员工可承继', '高技術料調劑藥局・部分員工可承繼'), rev="1億–2億日圓", profit="營業利益300萬–500萬日圓",
      price="1,500萬日圓", note=('广岛县北部高技术料调剂药局，部分员工可承继，要价约营业利益3–5倍；利润率薄、纯资产未公开，需核实。财务为卖方申报，未验证。', '廣島縣北部高技術料調劑藥局，部分員工可承繼，要價約營業利益3–5倍；利潤率薄、純資產未公開，需核實。財務為賣方申報，未驗證。')),
 dict(listed="2026-12-27", id="P80", ind=('餐饮服务', '餐飲服務'), region=('东京', '東京'),
      title=('全国多店展开的高収益体验型宠物咖啡', '全國多店展開的高收益體驗型寵物咖啡'), rev="3億–5億日圓", profit="營業利益1億–2億日圓",
      price="7億日圓", note=('全国多店铺展开的体验型宠物咖啡运营企业股权转让，要价约营业利益3.5–7倍；纯资产未公开，需核实。财务为卖方申报，未验证。', '全國多店舖展開的體驗型寵物咖啡運營企業股權轉讓，要價約營業利益3.5–7倍；純資產未公開，需核實。財務為賣方申報，未驗證。'))
,
 dict(listed="2026-12-28", id="P81", ind=("EC零售","EC零售"), region=("甲信越・北陸","甲信越・北陸"),
      title=("個人向けEC販売事業","個人向けEC販売事業"), rev="2億–3億日元", profit="營業利益2,000萬–5,000萬日元",
      price="2.2億日元", note=("面向個人消費者的EC銷售事業。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-28", id="P82", ind=("眼科診所","眼科診所"), region=("東北","東北"),
      title=("眼科診所","眼科診所"), rev="1億–2億日元", profit="營業利益500萬–1,000萬日元",
      price="90萬日元", note=("要價極低，推測附帶債務或條件承繼，詳情需核實。財務為賣方申報，未驗證。",)*2),
 dict(listed="2026-12-28", id="P83", ind=("婦人科診所","婦人科診所"), region=("宮城","宮城"),
      title=("高収益婦人科診所","高収益婦人科診所"), rev="未公開", profit="實質利益3,000萬日元以上",
      price="應相談", note=("宮城縣中心部婦人科診所，實質利益3,000萬日元以上。財務為賣方申報，未驗證。",)*2)

]

T = {
 "zh": dict(lang="zh-CN", brand="扶桑投资并购平台", other=("繁體版","tw.html"),
   title="扶桑投资并购平台｜日本投资标的与企业项目",
   kicker="日本企业项目 · 海外资本对接",
   h1="日本优质企业项目，<br>向海外资本开放",
   lead="扶桑投资并购平台立足东京，汇集日本正常运营、收益稳定、寻求资本与后继者的企业项目。收购、增资入股、业务合作、合资经营、代管理——合作方式灵活多变，按项目与投资家情况量身设计。",
   cta1="登记投资需求", cta2="浏览项目",
   modes_h="合作方式灵活多变", modes_sub="不预设单一模式。先看项目，再谈方式。",
   modes=[("股权收购","整体收购企业股权，接手经营或委托代管理，合适时机可再行转让。"),
          ("增资入股","以增资方式进入，成为股东共同成长，适合寻求资本扩张的企业。"),
          ("业务合作","渠道、货源、客户与技术合作先行，条件成熟再深化资本关系。"),
          ("合资与代管理","共同出资设立新主体，或由日本侧代为谈判、收购与管理。")],
   proj_h="精选项目", proj_sub="以下为正在对接的项目概要。财务数字为卖方申报口径，详细资料与公司实名在确认投资意向后一对一提供。新项目持续更新。",
   rev="年收", profit="利益", price="参考价格", ask="咨询此项目",
   proc_h="对接流程",
   steps=[("登记需求","告知预算与偏好，建立投资画像。"),("项目推送","按标准筛选，一对一发送中文资料。"),
          ("实名对接","确认意向后披露公司实名与概要。"),("尽职调查","核查财务与风险，出具中文结论。"),
          ("签约交割","律师、税理士协同完成交易。"),("投后支持","管理、渠道与数字化持续支援。")],
   faq_h="常见问题",
   faq=[("外国资本可以投资日本企业吗？","可以。原则上不受限制，涉及安全保障等指定业种时需事前申报，我们在筛选阶段先行确认。"),
        ("合作方式有哪些？","股权收购、增资入股、业务合作、合资、代收购代管理等均可，按项目情况灵活设计，不拘一格。"),
        ("费用如何收取？","按合作方式与项目规模在委托前书面确认，无隐藏费用。"),
        ("为什么项目不写公司名？","日本企业转让重视保密，公开实名会伤害企业价值。确认意向后一对一披露，这是卖方愿意拿出好项目的前提。")],
   form_h="登记投资需求", form_p="填写后我们按您的预算与偏好推送匹配项目。信息严格保密。",
   f_name="称呼", f_contact="联系方式（邮箱或微信）", f_budget="投资预算", f_pref="偏好行业与地区",
   budgets=["1,000万日元以下","1,000万–3,000万日元","3,000万–5,000万日元","5,000万–1亿日元","1亿–3亿日元","3亿日元以上","不限，看项目"],
   submit="提交登记",
   footer="扶桑投资并购平台 · 东京 · 运营：<a href=\"https://ysgi.co.jp/\">吉源株式会社</a><br>本平台提供项目信息对接与投资支援服务，不承诺投资收益。项目财务数据为卖方申报，决策前请以尽职调查结果为准。"),
 "tw": dict(lang="zh-TW", brand="扶桑投資併購平台", other=("简体版","index.html"),
   title="扶桑投資併購平台｜日本投資標的與企業專案",
   kicker="日本企業專案 · 海外資本對接",
   h1="日本優質企業專案，<br>向海外資本開放",
   lead="扶桑投資併購平台立足東京，匯集日本正常營運、收益穩定、尋求資本與後繼者的企業專案。收購、增資入股、業務合作、合資經營、代管理——合作方式靈活多變，按專案與投資家情況量身設計。",
   cta1="登記投資需求", cta2="瀏覽專案",
   modes_h="合作方式靈活多變", modes_sub="不預設單一模式。先看專案，再談方式。",
   modes=[("股權收購","整體收購企業股權，接手經營或委託代管理，合適時機可再行轉讓。"),
          ("增資入股","以增資方式進入，成為股東共同成長，適合尋求資本擴張的企業。"),
          ("業務合作","渠道、貨源、客戶與技術合作先行，條件成熟再深化資本關係。"),
          ("合資與代管理","共同出資設立新主體，或由日本側代為談判、收購與管理。")],
   proj_h="精選專案", proj_sub="以下為正在對接的專案概要。財務數字為賣方申報口徑，詳細資料與公司實名在確認投資意向後一對一提供。僅保留最近90天上架的專案，滿90天自動下架，確保資訊新鮮。",
   rev="年營收", profit="利益", price="參考價格", ask="諮詢此專案",
   proc_h="對接流程",
   steps=[("登記需求","告知預算與偏好，建立投資畫像。"),("專案推送","按標準篩選，一對一發送中文資料。"),
          ("實名對接","確認意向後披露公司實名與概要。"),("盡職調查","核查財務與風險，出具中文結論。"),
          ("簽約交割","律師、稅理士協同完成交易。"),("投後支援","管理、渠道與數位化持續支援。")],
   faq_h="常見問題",
   faq=[("外國資本可以投資日本企業嗎？","可以。原則上不受限制，涉及安全保障等指定業種時需事前申報，我們在篩選階段先行確認。"),
        ("合作方式有哪些？","股權收購、增資入股、業務合作、合資、代收購代管理等均可，按專案情況靈活設計，不拘一格。"),
        ("費用如何收取？","按合作方式與專案規模在委託前書面確認，無隱藏費用。"),
        ("為什麼專案不寫公司名？","日本企業轉讓重視保密，公開實名會傷害企業價值。確認意向後一對一披露，這是賣方願意拿出好專案的前提。")],
   form_h="登記投資需求", form_p="填寫後我們按您的預算與偏好推送匹配專案。資訊嚴格保密。", form_privacy="您提交的資訊僅用於回覆本次諮詢，不會用於其他目的，也不會提供給第三方。",
   f_name="稱呼", f_contact="聯絡方式（電郵或微信）", f_budget="投資預算", f_pref="偏好行業與地區",
   budgets=["1,000萬日圓以下","1,000萬–3,000萬日圓","3,000萬–5,000萬日圓","5,000萬–1億日圓","1億–3億日圓","3億日圓以上","不限，看專案"],
   submit="提交登記",
   footer="扶桑投資併購平台 · 東京 · 營運：<a href=\"https://ysgi.co.jp/\">吉源株式会社</a><br>本平台提供專案資訊對接與投資支援服務，不承諾投資收益。專案財務數據為賣方申報，決策前請以盡職調查結果為準。"),
 "en": dict(lang="en", brand="Fusou Japan M&A Platform", other=("繁體中文","index.html"),
   title="Fusou Japan M&A Platform | Japanese Businesses for Overseas Buyers",
   kicker="JAPANESE BUSINESSES · OVERSEAS CAPITAL",
   h1="Quality Japanese businesses,<br>open to overseas buyers",
   lead="Based in Tokyo, Fusou connects overseas capital with operating, profitable Japanese companies seeking investment or successors. Acquisition, capital increase, business alliance, joint venture, or managed acquisition — structures are designed case by case.",
   cta1="Register your interest", cta2="Browse listings",
   modes_h="Flexible deal structures", modes_sub="No single preset model. See the business first, then design the structure.",
   modes=[("Share acquisition","Acquire the company outright; run it yourself or delegate management, with resale possible at the right time."),
          ("Capital increase","Invest through new shares and grow as a shareholder — suited to companies seeking expansion capital."),
          ("Business alliance","Start with channels, sourcing, customers or technology; deepen into capital ties when ready."),
          ("JV & managed acquisition","Form a joint venture, or have our Japan side negotiate, acquire and manage on your behalf.")],
   proj_h="Featured listings", proj_sub="Anonymized summaries of businesses currently available. Financials are seller-reported; full details and company names are shared one-to-one after we confirm your interest. Listings older than 90 days are removed automatically.",
   rev="Revenue", profit="Profit", price="Asking price", ask="Enquire about this listing",
   proc_h="How it works",
   steps=[("Register","Tell us your budget and preferences."),("Matching","We screen listings and send English materials one-to-one."),
          ("Disclosure","Company name and details after interest is confirmed."),("Due diligence","Financial and risk review with an English summary."),
          ("Closing","Lawyers and tax accountants complete the deal."),("Post-deal support","Management, channels and digitalization support.")],
   faq_h="FAQ",
   faq=[("Can foreign capital buy Japanese companies?","Yes, in principle without restriction. Certain security-sensitive sectors require prior notification, which we check during screening."),
        ("What structures are available?","Share acquisition, capital increase, business alliance, joint venture, and managed acquisition/management — designed flexibly per deal."),
        ("How are fees charged?","Confirmed in writing before engagement, based on structure and deal size. No hidden fees."),
        ("Why are company names not shown?","Confidentiality protects business value in Japanese M&A. Names are disclosed one-to-one after interest is confirmed — the condition for sellers to offer good businesses.")],
   form_h="Register your interest", form_p="Tell us your budget and preferences and we will send matching listings. Strictly confidential.", form_privacy="The information you submit will be used only to respond to this enquiry. It will not be used for any other purpose or shared with third parties.",
   f_name="Your name", f_contact="Contact (email or WhatsApp)", f_budget="Investment budget", f_pref="Preferred sectors & regions",
   budgets=["Under ¥10M","¥10M–30M","¥30M–50M","¥50M–100M","¥100M–300M","Over ¥300M","Flexible — depends on the deal"],
   submit="Submit",
   footer="Fusou Japan M&A Platform · Tokyo · Operated by <a href=\"https://ysgi.co.jp/\">Yoshigen Co., Ltd.</a><br>We provide deal matching and investment support; returns are not guaranteed. Financials are seller-reported — rely on due diligence before deciding."),
}

CSS = """
[hidden]{display:none!important}*{box-sizing:border-box;margin:0;padding:0}
:root{--paper:#faf6ef;--ink:#1c2430;--muted:#5c6672;--accent:#b03a2e;--accent2:#1f3a5f;--line:#e3d9c8;--card:#fff}
body{font-family:"PingFang SC","PingFang TC","Hiragino Sans GB","Microsoft YaHei",sans-serif;background:var(--paper);color:var(--ink);line-height:1.7}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;background:rgba(250,246,239,.96);border-bottom:1px solid var(--line);z-index:10}
.nav{display:flex;align-items:center;justify-content:space-between;height:64px}
.logo{font-size:20px;font-weight:700;letter-spacing:.06em}.logo span{color:var(--accent)}
.nav a{color:var(--ink);text-decoration:none;margin-left:20px;font-size:15px}
.nav .cta{background:var(--accent);color:#fff;padding:8px 18px;border-radius:6px}
.hero{padding:76px 0 64px;background:linear-gradient(180deg,#f3ead9,var(--paper))}
.kicker{color:var(--accent);font-weight:700;letter-spacing:.25em;font-size:13px}
.hero h1{font-size:42px;line-height:1.3;margin:16px 0 18px}
.hero p{font-size:18px;color:var(--muted);max-width:760px}
.btns{margin-top:30px;display:flex;gap:14px;flex-wrap:wrap}
.btn{display:inline-block;padding:13px 28px;border-radius:6px;text-decoration:none;font-weight:700}
.btn.primary{background:var(--accent);color:#fff}.btn.ghost{border:1px solid var(--accent2);color:var(--accent2)}
section{padding:64px 0}h2{font-size:30px;margin-bottom:12px}
.sub{color:var(--muted);max-width:760px;margin-bottom:34px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:26px;display:flex;flex-direction:column}
.card h3{font-size:19px;color:var(--accent2);margin-bottom:8px}
.card p{color:var(--muted);font-size:15px}
.tag{display:inline-block;background:#f3ead9;color:var(--accent);font-size:12px;font-weight:700;padding:2px 10px;border-radius:99px;margin:0 6px 12px 0}
.meta{margin:14px 0;font-size:15px}.meta b{color:var(--accent2)}
.card .ask{margin-top:auto;padding-top:16px}
.card .ask a{color:var(--accent);font-weight:700;text-decoration:none}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:20px}
.step{border-top:3px solid var(--accent);padding-top:16px}
.step b{color:var(--accent);font-size:14px;letter-spacing:.15em}
.step h3{font-size:18px;margin:6px 0}.step p{color:var(--muted);font-size:15px}
.faq details{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:18px 22px;margin-bottom:12px}
.faq summary{font-weight:700;cursor:pointer}.faq p{color:var(--muted);margin-top:10px;font-size:15px}
.form{background:var(--accent2);color:#fff;border-radius:12px;padding:40px}
.form h2{color:#fff}.form p{color:#c9d4e4;margin-bottom:20px}
.form label{display:block;font-size:14px;margin:14px 0 6px}
.form input,.form select,.form textarea{width:100%;padding:12px;border:none;border-radius:6px;font-size:15px}
.form button{margin-top:22px;background:var(--accent);color:#fff;border:none;padding:14px 34px;border-radius:6px;font-size:16px;font-weight:700;cursor:pointer}
footer{border-top:1px solid var(--line);padding:36px 0;color:var(--muted);font-size:14px}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:22px;align-items:center}.fbtn{border:1px solid var(--line);background:#fff;color:var(--ink);padding:7px 16px;border-radius:99px;cursor:pointer;font-size:14px}.fbtn.on{background:var(--accent);color:#fff;border-color:var(--accent)}
@media(max-width:640px){.hero h1{font-size:30px}.nav{height:auto;padding:10px 0;flex-wrap:wrap;gap:6px}.nav a{margin-left:12px;font-size:14px}.logo{font-size:17px}section{padding:44px 0}}
"""


# 繁體轉換（專案數字欄位共用簡體寫法，輸出時轉繁）
_TW = str.maketrans({"约":"約","亿":"億","万":"萬","营":"營","业":"業","调":"調","实":"實","态":"態","预":"預","计":"計","净":"淨","资":"資","产":"產","无":"無","历":"歷","参":"參","价":"價","长":"長","间":"間","关":"關","东":"東","冲":"沖","绳":"繩",
 "后":"後","经":"經","报":"報","竞":"競","决":"決","标":"標","参":"參","考":"考","个":"個","为":"為","与":"與","这":"這","国":"國","时":"時","对":"對","开":"開","进":"進","还":"還","过":"過","现":"現","发":"發","点":"點","门":"門","问":"問","买":"買","卖":"賣","读":"讀","说":"說","话":"話","语":"語","谁":"誰","谢":"謝","请":"請","让":"讓","给":"給","从":"從","么":"麼","样":"樣","将":"將","应":"應","该":"該","当":"當","总":"總","机":"機","术":"術","权":"權","证":"證","识":"識","设":"設","许":"許","诉":"訴","论":"論","议":"議","记":"記","讲":"講","课":"課","谈":"談","财":"財","责":"責","败":"敗","账":"賬","货":"貨","质":"質","贩":"販","贪":"貪","贫":"貧","购":"購","贴":"貼","贵":"貴","贷":"貸","贸":"貿","费":"費","贺":"賀","贼":"賊","赁":"賃","赋":"賦","赌":"賭","赎":"贖","赏":"賞","赐":"賜","赖":"賴","赚":"賺","赛":"賽","赞":"讚","赠":"贈","赢":"贏","赶":"趕","趋":"趨","跃":"躍","践":"踐","踪":"蹤","车":"車","轨":"軌","军":"軍","轩":"軒","轮":"輪","软":"軟","轰":"轟","轴":"軸","轻":"輕","载":"載","轿":"轎","较":"較","辅":"輔","辆":"輛","辈":"輩","辉":"輝","辊":"輥","辐":"輻","辑":"輯","输":"輸","辖":"轄","辗":"輾","辘":"轆","辙":"轍","辞":"辭","辟":"闢","办":"辦","辩":"辯","农":"農","边":"邊","辽":"遼","达":"達","迁":"遷","迈":"邁","运":"運","远":"遠","违":"違","连":"連","迟":"遲","迪":"迪","述":"述","迹":"跡","追":"追","适":"適","逃":"逃","选":"選","逊":"遜","递":"遞","途":"途","逗":"逗","这":"這","逻":"邏","逼":"逼","逾":"逾","遁":"遁","遂":"遂","遇":"遇","遗":"遺","遥":"遙","适":"適","迟":"遲","遵":"遵","迁":"遷","选":"選","辽":"遼","避":"避","邀":"邀","迈":"邁","还":"還","边":"邊","邓":"鄧","邮":"郵","邻":"鄰",
 "亏":"虧","损":"損","额":"額","现":"現","纯":"純","负":"負","债":"債","务":"務","员":"員","厂":"廠","场":"場","园":"園","医":"醫","疗":"療","护":"護","药":"藥","剂":"劑","卫":"衛","产":"產","业":"業","农":"農","渔":"漁","矿":"礦","钢":"鋼","铁":"鐵","铝":"鋁","铜":"銅","银":"銀","锌":"鋅","锡":"錫","铅":"鉛","铸":"鑄","锻":"鍛","焊":"焊","涂":"塗","装":"裝","饰":"飾","纺":"紡","织":"織","缝":"縫","纸":"紙","浆":"漿","胶":"膠","塑":"塑","玻":"玻","璃":"璃","窑":"窯","砖":"磚","瓦":"瓦","仓":"倉","储":"儲","运":"運","输":"輸","递":"遞","邮":"郵","电":"電","话":"話","网":"網","络":"絡","软":"軟","硬":"硬","盘":"盤","显":"顯","屏":"屏","键":"鍵","鼠":"鼠","标":"標","签":"籤","册":"冊","页":"頁","码":"碼","编":"編","辑":"輯","译":"譯","释":"釋","录":"錄","摄":"攝","影":"影","视":"視","频":"頻","声":"聲","乐":"樂","剧":"劇","戏":"戲","艺":"藝","术":"術","画":"畫","书":"書","诗":"詩","词":"詞","赋":"賦","颂":"頌","赞":"讚","礼":"禮","仪":"儀","庆":"慶","节":"節","假":"假","休":"休","闲":"閒","娱":"娛","欢":"歡","喜":"喜","忧":"憂","愁":"愁","恼":"惱","怒":"怒","惧":"懼","惊":"驚","讶":"訝","叹":"嘆","咏":"詠"})
def tw(x): return x.translate(_TW).replace("日元", "日圓")

FILTER_JS = "<script>\n(function(){\n  var DAY=86400000, now=Date.now();\n  var cards=[].slice.call(document.querySelectorAll('.proj'));\n  // 上架滿90天自動下架\n  cards.forEach(function(c){\n    var d=Date.parse(c.dataset.date+'T00:00:00+09:00');\n    if(!isNaN(d) && now-d>90*DAY){ c.remove(); }\n  });\n  cards=[].slice.call(document.querySelectorAll('.proj'));\n  var count=document.getElementById('pcount');\n  function show(cat){\n    var n=0;\n    cards.forEach(function(c){\n      var ok=(cat==='all'||c.dataset.cat===cat);\n      c.style.display=ok?'':'none'; if(ok)n++;\n    });\n    if(count)count.textContent=document.documentElement.lang==='en'?(n+' listings'):('共 '+n+' 個專案');\n  }\n  document.querySelectorAll('.fbtn').forEach(function(b){\n    b.addEventListener('click',function(){\n      document.querySelectorAll('.fbtn').forEach(function(x){x.classList.remove('on')});\n      b.classList.add('on'); show(b.dataset.f);\n    });\n  });\n  show('all');\n})();\n</script>\n"


# 表單接通（Tony 2026-12-23 已驗證：POST /api/inquiry → email + Telegram 機器人）
# 此腳本原由 VPS 側注入，現烘焙進生成器，更新網站不得移除/改名欄位順序
# （name/contact/budget/preference 按表單 input 順序取）。dataset.jpcWired 防重複綁定。
INQUIRY_JS = '<script>(function(){var f=document.querySelector("#inquiry form");if(!f||f.dataset.jpcWired)return;var os=f.getAttribute("onsubmit")||"";if(f.getAttribute("action")||os.indexOf("return false")===-1)return;f.dataset.jpcWired="1";f.addEventListener("submit",function(ev){ev.preventDefault();var inputs=f.querySelectorAll("input,select,textarea");var fd=new FormData();fd.append("name",inputs[0]?inputs[0].value:"");fd.append("contact",inputs[1]?inputs[1].value:"");fd.append("budget",inputs[2]?inputs[2].value:"");fd.append("preference",inputs[3]?inputs[3].value:"");var btn=f.querySelector("button[type=submit]");var msg=f.querySelector(".jpc-msg");if(!msg){msg=document.createElement("p");msg.className="jpc-msg";msg.style.marginTop="12px";f.appendChild(msg);}if(btn)btn.disabled=true;msg.textContent=document.documentElement.lang==="en"?"Submitting…":"提交中…";fetch("/api/inquiry",{method:"POST",body:fd}).then(function(r){return r.json();}).then(function(d){if(d.status==="success"){msg.textContent=document.documentElement.lang==="en"?"Received. We will contact you based on your budget and preferences.":"登記已收到，我們會按您的預算與偏好聯絡您。";f.reset();}else{msg.textContent=d.message||(document.documentElement.lang==="en"?"Submission failed. Please try again later.":"提交失敗，請稍後再試。");}}).catch(function(){msg.textContent=document.documentElement.lang==="en"?"Submission failed. Please try again later.":"提交失敗，請稍後再試。";}).finally(function(){if(btn)btn.disabled=false;});});})();</script>'

# 點「諮詢此專案」時把專案編號寫進偏好欄首行，表單欄位順序與 INQUIRY_JS 不動，
# 後端收到的 preference 自帶專案標記，詢價才知道問的是哪一件。
PREFILL_JS = """<script>
(function(){
  var ta=document.querySelector("#inquiry textarea");
  if(!ta)return;
  document.querySelectorAll("[data-ask]").forEach(function(a){
    a.addEventListener("click",function(){
      var line=(document.documentElement.lang==="en"?"Enquiry: ":"諮詢專案：")+a.dataset.ask;
      var v=ta.value.replace(/^諮詢專案：.*\\n?/,"");
      ta.value=line+(v?"\\n"+v:"\\n");
    });
  });
})();
</script>
"""

GROUPS = {"建設服務":"建設・不動產","建設諮詢":"建設・不動產","不動產服務":"建設・不動產","檢查檢測":"建設・不動產","住宅建築":"建設・不動產",
 "人材服務":"人材・教育","教育培訓":"人材・教育",
 "遊戲開發":"IT・內容","內容製作":"IT・內容",
 "物流運輸":"物流・運輸","物流倉儲":"物流・運輸","汽車租賃":"物流・運輸",
 "醫療健康":"醫療・福祉・食品","食品製造":"醫療・福祉・食品","介護服務":"醫療・福祉・食品","福祉服務":"醫療・福祉・食品","健康機器製造":"醫療・福祉・食品","醫療介護":"醫療・福祉・食品","食品批發":"醫療・福祉・食品","零售":"零售・批發","批發":"零售・批發","電商零售":"零售・批發","土木工事":"建設・不動產","住宿":"住宿・服務","IT服務":"IT・內容","製造業":"製造業","汽車服務":"物流・運輸","解體工事":"建設・不動產","調劑藥局":"醫療・福祉・食品","健身服務":"住宿・服務","設備工事":"建設・不動產","餐飲服務":"醫療・福祉・食品","美容服務":"住宿・服務","租賃服務":"住宿・服務"}
def grp(p,i): return GROUPS.get(p["ind"][i], p["ind"][i])
GROUPS_EN = {"Construction services":"Construction & Real Estate","Construction consulting":"Construction & Real Estate","Real estate services":"Construction & Real Estate","Inspection & testing":"Construction & Real Estate","Residential construction":"Construction & Real Estate","Civil engineering":"Construction & Real Estate","Demolition works":"Construction & Real Estate","Facility works":"Construction & Real Estate",
 "HR services":"HR & Education","Education & training":"HR & Education",
 "Game development":"IT & Content","Content production":"IT & Content","IT services":"IT & Content",
 "Logistics & transport":"Logistics & Transport","Logistics & warehousing":"Logistics & Transport","Car rental":"Logistics & Transport","Auto services":"Logistics & Transport",
 "Medical & healthcare":"Medical, Welfare & Food","Food manufacturing":"Medical, Welfare & Food","Care services":"Medical, Welfare & Food","Welfare services":"Medical, Welfare & Food","Health equipment manufacturing":"Medical, Welfare & Food","Medical care":"Medical, Welfare & Food","Food wholesale":"Medical, Welfare & Food","Dispensing pharmacy":"Medical, Welfare & Food","Restaurant services":"Medical, Welfare & Food",
 "Retail":"Retail & Wholesale","Wholesale":"Retail & Wholesale","E-commerce retail":"Retail & Wholesale",
 "Hospitality":"Hospitality & Services","Fitness services":"Hospitality & Services","Manufacturing":"Manufacturing","Beauty services":"Hospitality & Services","Rental services":"Hospitality & Services"}
def grp_en(ind): return GROUPS_EN.get(ind, ind)
import os as _os
EN_PROJECTS = {}
_en_path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "projects_en.json")
if _os.path.exists(_en_path):
    EN_PROJECTS = {x["id"]: x for x in json.load(open(_en_path, encoding="utf-8"))}

def render(code):
    t = T[code]; i = 0 if code == "zh" else 1
    cards = ""
    if code == "en":
        for p in PROJECTS:
            e = EN_PROJECTS.get(p["id"])
            if not e: continue
            cards += f"""<div class="card proj" data-cat="{grp_en(e['ind'])}" data-date="{p['listed']}"><div><span class="tag">{e['ind']}</span><span class="tag">{e['region']}</span></div>
<h3>{e['title']}</h3><p>{e['note']}</p>
<div class="meta">{t['rev']} <b>{e['rev']}</b><br>{t['profit']} <b>{e['profit']}</b><br>{t['price']} <b>{e['price']}</b></div>
<div class="ask"><a href="#inquiry" data-ask="{html.escape(p['id'] + ' | ' + e['title'] + ' (' + e['region'] + ')', quote=True)}">{t['ask']} →</a></div></div>"""
        cats = []
        for p in PROJECTS:
            e = EN_PROJECTS.get(p["id"])
            if e and grp_en(e["ind"]) not in cats: cats.append(grp_en(e["ind"]))
        filterbar = '<div class="filters"><button class="fbtn on" data-f="all">All</button>' + "".join(
            f'<button class="fbtn" data-f="{c}">{c}</button>' for c in cats) + '<span id="pcount" style="color:var(--muted);font-size:14px;margin-left:10px"></span></div>'
        return _page(code, t, cards, filterbar)
    for p in PROJECTS:
        cards += f"""<div class="card proj" data-cat="{grp(p,i)}" data-date="{p['listed']}"><div><span class="tag">{p['ind'][i]}</span><span class="tag">{p['region'][i]}</span></div>
<h3>{p['title'][i]}</h3><p>{p['note'][i]}</p>
<div class="meta">{t['rev']} <b>{tw(p['rev'])}</b><br>{t['profit']} <b>{tw(p['profit'])}</b><br>{t['price']} <b>{tw(p['price'])}</b></div>
<div class="ask"><a href="#inquiry" data-ask="{html.escape(p['id'] + '｜' + p['title'][i] + '（' + p['region'][i] + '）', quote=True)}">{t['ask']} →</a></div></div>"""

    cats = []
    for p in PROJECTS:
        g=grp(p,i)
        if g not in cats: cats.append(g)
    filterbar = '<div class="filters"><button class="fbtn on" data-f="all">全部</button>' + "".join(
        f'<button class="fbtn" data-f="{c}">{c}</button>' for c in cats) + '<span id="pcount" style="color:var(--muted);font-size:14px;margin-left:10px"></span></div>'
    return _page(code, t, cards, filterbar)

def _page(code, t, cards, filterbar):
    modes = "".join(f'<div class="card"><h3>{m[0]}</h3><p>{m[1]}</p></div>' for m in t["modes"])
    steps = "".join(f'<div class="step"><b>STEP {n+1}</b><h3>{s[0]}</h3><p>{s[1]}</p></div>' for n, s in enumerate(t["steps"]))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    budgets = "".join(f"<option>{b}</option>" for b in t["budgets"])
    brand_html = t["brand"].replace("投资并购", "<span>投资并购</span>").replace("投資併購", "<span>投資併購</span>").replace("Japan M&A", "<span>Japan M&A</span>")
    home = "en.html" if code == "en" else "index.html"
    home_label = "Home" if code == "en" else "首頁"
    lang_link = '<a href="index.html">繁體中文</a>' if code == "en" else '<a href="en.html">English</a>'
    canon = "https://jpc.cc.cd/en.html" if code == "en" else "https://jpc.cc.cd/"
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['lead'][:110]}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="zh-TW" href="https://jpc.cc.cd/">
<link rel="alternate" hreflang="en" href="https://jpc.cc.cd/en.html">
<link rel="alternate" hreflang="x-default" href="https://jpc.cc.cd/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{t['brand']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['lead'][:110]}">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary">
<style>{CSS}</style></head><body>
<header><div class="wrap nav"><a class="logo" href="{home}" style="text-decoration:none;color:var(--ink)">{brand_html}</a>
<nav><a href="{home}">{home_label}</a><a href="#modes">{t['modes_h']}</a><a href="#projects">{t['proj_h']}</a><a href="#process">{t['proc_h']}</a><a href="#faq">{t['faq_h']}</a>{lang_link}<a class="cta" href="#inquiry">{t['cta1']}</a></nav></div></header>
<div class="hero"><div class="wrap"><div class="kicker">{t['kicker']}</div>
<h1>{t['h1']}</h1><p>{t['lead']}</p>
<div class="btns"><a class="btn primary" href="#inquiry">{t['cta1']}</a><a class="btn ghost" href="#projects">{t['cta2']}</a></div>
</div></div>
<section id="modes"><div class="wrap"><h2>{t['modes_h']}</h2><p class="sub">{t['modes_sub']}</p>
<div class="grid">{modes}</div></div></section>
<section id="projects" style="background:#f3ead9"><div class="wrap"><h2>{t['proj_h']}</h2><p class="sub">{t['proj_sub']}</p>
{filterbar}<div class="grid" id="pgrid">{cards}</div></div></section>
<section id="process"><div class="wrap"><h2>{t['proc_h']}</h2><div class="steps">{steps}</div></div></section>
<section id="faq" class="faq"><div class="wrap"><h2>{t['faq_h']}</h2>{faq}</div></section>
<section id="inquiry"><div class="wrap"><div class="form"><h2>{t['form_h']}</h2><p>{t['form_p']}</p>
<form onsubmit="return false">
<label>{t['f_name']}</label><input type="text">
<label>{t['f_contact']}</label><input type="text">
<label>{t['f_budget']}</label><select>{budgets}</select>
<label>{t['f_pref']}</label><textarea rows="3"></textarea>
<button type="submit">{t['submit']}</button></form><p style="margin-top:14px;font-size:13px;color:#c9d4e4">{t.get('form_privacy','')}</p></div></div></section>
<footer><div class="wrap"><p style="margin-bottom:14px"><a href="{home}">{home_label}</a> · <a href="#modes">{t['modes_h']}</a> · <a href="#projects">{t['proj_h']}</a> · <a href="#process">{t['proc_h']}</a> · <a href="#faq">{t['faq_h']}</a> · <a href="#inquiry">{t['cta1']}</a></p>{t['footer']}</div></footer>
{FILTER_JS}{PREFILL_JS}{INQUIRY_JS}
</body></html>"""

if __name__ == "__main__":
    # Tony 2026-12-23: 網站全用繁體中文，不要簡體。index.html 即繁體版。
    open("index.html", "w", encoding="utf-8").write(render("tw"))
    open("en.html", "w", encoding="utf-8").write(render("en"))
    open("tw.html", "w", encoding="utf-8").write(
        '<!DOCTYPE html><html lang="zh-TW"><head><meta charset="utf-8">'
        '<meta http-equiv="refresh" content="0;url=index.html">'
        '<title>扶桑投資併購平台</title></head><body></body></html>')
    open("sitemap.xml", "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        '  <url><loc>https://jpc.cc.cd/</loc><changefreq>daily</changefreq><priority>1.0</priority>'
        '<xhtml:link rel="alternate" hreflang="zh-TW" href="https://jpc.cc.cd/"/>'
        '<xhtml:link rel="alternate" hreflang="en" href="https://jpc.cc.cd/en.html"/></url>\n'
        '  <url><loc>https://jpc.cc.cd/en.html</loc><changefreq>daily</changefreq><priority>0.9</priority>'
        '<xhtml:link rel="alternate" hreflang="zh-TW" href="https://jpc.cc.cd/"/>'
        '<xhtml:link rel="alternate" hreflang="en" href="https://jpc.cc.cd/en.html"/></url>\n'
        '</urlset>\n')
    open("robots.txt", "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\nSitemap: https://jpc.cc.cd/sitemap.xml\n")
    print("built index.html + en.html + tw.html + sitemap.xml + robots.txt,", len(PROJECTS), "projects")
