/* ==========================================================================
   行业词汇库 · 主题术语包（编辑撰写，非原表）
   --------------------------------------------------------------------------
   由 tools/build_glossary_terms.py 生成，改内容请改脚本后重跑：
       python tools/build_glossary_terms.py
   结构：groups[{key, cn, en, intro}] + terms[{g, en, cn, tag, note, ex?}]
   ========================================================================== */
window.PK_GLOSSARY_TERMS = {
  "groups": [
    {
      "key": "trade",
      "cn": "报价与贸易术语",
      "en": "Trade & Incoterms",
      "intro": "Incoterms 2020 十一个术语的边界、报价单与形式发票里的字段，以及交期与有效期怎么起算。写报价前先过一遍这一组。"
    },
    {
      "key": "payment",
      "cn": "付款与结算",
      "en": "Payment & Settlement",
      "intro": "电汇、信用证、托收与账期四大类的常用词，以及审证时绕不开的银行角色与单据节点。"
    },
    {
      "key": "docs",
      "cn": "单证与物流",
      "en": "Documents & Logistics",
      "intro": "一票货从订舱到到港会用到的单据、时间点与费用名。和单证物流主题的句式、模板配着用。"
    },
    {
      "key": "expo",
      "cn": "展会与客户拜访",
      "en": "Exhibitions & Visits",
      "intro": "展前邀约、现场看样、展后跟进与工厂参观的常用说法；发邀约、写展后邮件时对照着查。"
    },
    {
      "key": "calls",
      "cn": "电话与视频会议",
      "en": "Calls & Meetings",
      "intro": "约会议、开会、控场到收尾的流程词；打国际电话和跨时区视频会议都用得上。"
    },
    {
      "key": "outreach",
      "cn": "客户开发与跟进",
      "en": "Outreach & Follow-up",
      "intro": "找客户、写开发信、跟进、处理异议与唤醒老客户的词汇；开发节奏卡住时回来查一眼。"
    },
    {
      "key": "contract",
      "cn": "合同与条款",
      "en": "Contracts & Clauses",
      "intro": "从 PO 到质保、索赔、不可抗力与争议解决：一份销售合同里最常出现的 20 个词。"
    },
    {
      "key": "culture",
      "cn": "跨文化沟通",
      "en": "Cross-cultural Communication",
      "intro": "直接与委婉、面子与层级、节日与假期：和不同市场客户打交道时，先把分寸对齐。"
    }
  ],
  "terms": [
    {
      "g": "trade",
      "en": "EXW (Ex Works)",
      "cn": "工厂交货",
      "tag": "Incoterms 2020",
      "note": "卖方在自己场所把货交给买方即完成交货，买方负责装货、出口报关和全部运输。卖方义务最小，买方自提常用。",
      "ex": "Price: USD 4.20/pc EXW Ningbo, Incoterms 2020."
    },
    {
      "g": "trade",
      "en": "FCA (Free Carrier)",
      "cn": "货交承运人",
      "tag": "Incoterms 2020",
      "note": "卖方在指定地点把货物交给买方指定的承运人即完成交货。空运、陆运更适用；**FOB 只适合海运/内河**。",
      "ex": "We will deliver FCA Shanghai Pudong Airport on 12 March."
    },
    {
      "g": "trade",
      "en": "FOB (Free On Board)",
      "cn": "装运港船上交货",
      "tag": "Incoterms 2020",
      "note": "风险在货物**装上船**时转移，之后的海运费与风险由买方承担。只能用于海运/内河；写全「FOB + 装运港 + Incoterms 2020」。",
      "ex": "USD 4.20/pc FOB Ningbo, Incoterms 2020."
    },
    {
      "g": "trade",
      "en": "CFR (Cost and Freight)",
      "cn": "成本加运费",
      "tag": "Incoterms 2020",
      "note": "卖方付海运费到目的港，但**风险仍在装船时转移**。保险由买方自己安排，别误以为 CFR 含保险。",
      "ex": "We quote CFR Hamburg; risk passes when the goods are on board in Ningbo."
    },
    {
      "g": "trade",
      "en": "CIF (Cost, Insurance and Freight)",
      "cn": "成本、保险费加运费",
      "tag": "Incoterms 2020",
      "note": "卖方付海运费并投保，最低险别 ICC(C)、保额通常 110% 发票金额；风险仍在装船时转移。",
      "ex": "CIF Hamburg: ocean freight and ICC(C) cover at 110% of invoice value are included."
    },
    {
      "g": "trade",
      "en": "CPT (Carriage Paid To)",
      "cn": "运费付至",
      "tag": "Incoterms 2020",
      "note": "卖方付运费到指定目的地，风险在交给**第一承运人**时转移；适用于任何运输方式（含空运、多式联运）。"
    },
    {
      "g": "trade",
      "en": "CIP (Carriage and Insurance Paid To)",
      "cn": "运费和保险费付至",
      "tag": "Incoterms 2020",
      "note": "卖方付运费并投保，Incoterms 2020 下默认 ICC(A) 一切险、保额 110%；任何运输方式都可用。"
    },
    {
      "g": "trade",
      "en": "DAP (Delivered at Place)",
      "cn": "目的地交货",
      "tag": "Incoterms 2020",
      "note": "卖方把货运到指定地点、**待卸货**时交给买方，风险在目的地转移；进口清关与关税由买方负责。"
    },
    {
      "g": "trade",
      "en": "DPU (Delivered at Place Unloaded)",
      "cn": "卸货地交货",
      "tag": "Incoterms 2020",
      "note": "卖方在目的地把货**卸下**才完成交货；是唯一要求卖方承担卸货责任的术语（原 DAT 更名而来）。"
    },
    {
      "g": "trade",
      "en": "DDP (Delivered Duty Paid)",
      "cn": "完税后交货",
      "tag": "Incoterms 2020",
      "note": "卖方办出口与**进口清关并付关税**，责任最重。接 DDP 前先确认自己能在进口国合规申报，否则别轻易答应。",
      "ex": "DDP our warehouse in Leeds is possible, but we need your EORI number first."
    },
    {
      "g": "trade",
      "en": "Incoterms 2020",
      "cn": "国际贸易术语解释通则 2020",
      "tag": "规则",
      "note": "ICC 制定的贸易术语规则，规定交货、风险、费用与手续的分界。合同里必须写全「术语 + 地点 + Incoterms 2020」。"
    },
    {
      "g": "trade",
      "en": "Quotation",
      "cn": "报价单",
      "tag": "报价",
      "note": "正式报价文件：产品、规格、单价、数量阶梯、术语、付款、交期、有效期缺一不可。**不是形式发票**，不能直接拿去付款。"
    },
    {
      "g": "trade",
      "en": "Proforma Invoice (PI)",
      "cn": "形式发票",
      "tag": "报价",
      "note": "订单确认与付款/开证的依据。需注明 PI 编号、产品、数量、单价、术语、付款条件、有效期与银行信息。"
    },
    {
      "g": "trade",
      "en": "Price List",
      "cn": "价目表",
      "tag": "报价",
      "note": "产品的标准报价清单，通常带 MOQ 与阶梯价；是报价的基础，不等于针对某次询盘的最终报价。"
    },
    {
      "g": "trade",
      "en": "Target Price",
      "cn": "目标价",
      "tag": "谈判",
      "note": "客户的心理价位。别直接说做不到，给两个选项：同价降配，或保配置小步加价。",
      "ex": "Our target price is USD 3.90/pc FOB Ningbo for 5,000 pcs."
    },
    {
      "g": "trade",
      "en": "MOQ (Minimum Order Quantity)",
      "cn": "最小起订量",
      "tag": "订单",
      "note": "低于这个数量不接单或要加价。报价时同时写 MOQ 与 MOQ 以上的数量阶梯。"
    },
    {
      "g": "trade",
      "en": "Lead Time (LT)",
      "cn": "交货周期",
      "tag": "交期",
      "note": "从下单到交货的周期。必须写**起算点**：收到定金 / 确认 artwork / 收到 L/C；起算点不同，天数没有可比性。",
      "ex": "Lead time: 30 days after deposit and artwork approval."
    },
    {
      "g": "trade",
      "en": "Validity",
      "cn": "报价有效期",
      "tag": "报价",
      "note": "报价单上写明「valid for 30 days」。原料或运费波动大时缩短有效期，过期前要调价先书面通知。"
    },
    {
      "g": "trade",
      "en": "Sample Charge",
      "cn": "样品费",
      "tag": "打样",
      "note": "样品本身与快递的费用。常见口径：样品费先收、下单后退；或免费样品、运费到付。写清是否可退。"
    },
    {
      "g": "trade",
      "en": "Tooling Cost / Mold Cost",
      "cn": "开模费 / 模具费",
      "tag": "打样",
      "note": "定制外壳、压铸或注塑模具的一次性费用。谈的时候写清归属：客户付、达到某数量返还，还是摊入单价。"
    },
    {
      "g": "payment",
      "en": "T/T (Telegraphic Transfer)",
      "cn": "电汇",
      "tag": "结算",
      "note": "国际电汇，外贸最常用。常见 30% 定金 + 70% 尾款；务必写清百分比、币种和付款节点。",
      "ex": "Payment: 30% T/T deposit, 70% balance against copy of B/L."
    },
    {
      "g": "payment",
      "en": "Deposit / Down Payment",
      "cn": "定金",
      "tag": "结算",
      "note": "下单时预付的款项，常见 30%。卖方收到定金才开始排产；收款后要回一封收款确认。"
    },
    {
      "g": "payment",
      "en": "Balance Payment",
      "cn": "尾款",
      "tag": "结算",
      "note": "定金之外的剩余货款。写清是「before shipment」还是「against copy of B/L」——前者没收到不发货，后者发提单副本后催款。"
    },
    {
      "g": "payment",
      "en": "L/C (Letter of Credit)",
      "cn": "信用证",
      "tag": "信用证",
      "note": "银行有条件的付款承诺：单证相符就付款，不看货。常见「不可撤销即期跟单信用证」。"
    },
    {
      "g": "payment",
      "en": "Applicant",
      "cn": "申请人",
      "tag": "信用证",
      "note": "向银行申请开证的买方；信用证里的申请人名称、地址要与合同一致。"
    },
    {
      "g": "payment",
      "en": "Beneficiary",
      "cn": "受益人",
      "tag": "信用证",
      "note": "信用证项下有权收款的一方，通常是卖方。证上受益人名称必须与公司注册名完全一致。"
    },
    {
      "g": "payment",
      "en": "Issuing Bank",
      "cn": "开证行",
      "tag": "信用证",
      "note": "应买方申请开出信用证的银行，承担第一性付款责任；资信弱的开证行要留意是否需保兑。"
    },
    {
      "g": "payment",
      "en": "Advising Bank",
      "cn": "通知行",
      "tag": "信用证",
      "note": "向受益人转交信用证并核验真伪的银行，通常由开证行通过 SWIFT 选定。"
    },
    {
      "g": "payment",
      "en": "Confirming Bank",
      "cn": "保兑行",
      "tag": "信用证",
      "note": "在开证行之外再加一道付款保证的银行。开证行资信一般或买家所在国有风险时，可要求加保兑。"
    },
    {
      "g": "payment",
      "en": "Sight L/C",
      "cn": "即期信用证",
      "tag": "信用证",
      "note": "单证相符后即期付款（at sight）；对卖方现金流最友好的一种信用证。"
    },
    {
      "g": "payment",
      "en": "Usance L/C",
      "cn": "远期信用证",
      "tag": "信用证",
      "note": "约定见票或提单日后 30/60/90 天付款；买方相当于拿到账期，卖方要算资金成本。",
      "ex": "Usance L/C at 60 days from B/L date."
    },
    {
      "g": "payment",
      "en": "D/P (Documents against Payment)",
      "cn": "付款交单",
      "tag": "托收",
      "note": "买方付款后银行才交单。卖方仍担着「客户不付款、货在港上」的风险；金额小、客户资信一般时慎用。"
    },
    {
      "g": "payment",
      "en": "D/A (Documents against Acceptance)",
      "cn": "承兑交单",
      "tag": "托收",
      "note": "买方承兑汇票就能拿到单据，到期才付款；风险比 D/P 高，一般只给老客户。"
    },
    {
      "g": "payment",
      "en": "O/A (Open Account)",
      "cn": "赊销 / 账期",
      "tag": "结算",
      "note": "先发货、后收款的账期结算，例如「O/A 60 days after B/L date」。靠信用保险或担保兜底。"
    },
    {
      "g": "payment",
      "en": "Soft Clause",
      "cn": "软条款",
      "tag": "信用证",
      "note": "信用证里由买方单方控制付款生效的条款（如会签证书、收到买家通知才生效、船公司须由买方指定）。看到就要求改证。"
    },
    {
      "g": "payment",
      "en": "Discrepancy",
      "cn": "不符点",
      "tag": "信用证",
      "note": "交单与信用证条款不一致的地方（金额、日期、品名、提单抬头等）。银行可拒付或扣不符点费，审单要逐项对。"
    },
    {
      "g": "payment",
      "en": "Amendment",
      "cn": "改证",
      "tag": "信用证",
      "note": "对已开立信用证的修改（金额、装期、有效期、单据要求）。须受益人接受并确认后才生效。",
      "ex": "Please request an amendment to extend the latest shipment date to 30 June."
    },
    {
      "g": "payment",
      "en": "SWIFT MT700",
      "cn": "开证报文",
      "tag": "信用证",
      "note": "开立跟单信用证的标准报文格式。审证常看 31D（到期日/地）、44C（最迟装运期）、48（交单期限）等栏位。"
    },
    {
      "g": "payment",
      "en": "Bank Charges",
      "cn": "银行费用",
      "tag": "结算",
      "note": "开证、通知、议付、付款各环节的手续费。合同里写清「all bank charges outside China are for the buyer's account」。"
    },
    {
      "g": "payment",
      "en": "Payment Terms",
      "cn": "付款条件",
      "tag": "结算",
      "note": "付款方式 + 比例 + 节点 + 币种 + 费用一整套。只写「T/T」不算付款条件，至少写到「30% 定金 + 70% 见提单副本」。"
    },
    {
      "g": "docs",
      "en": "Commercial Invoice (CI)",
      "cn": "商业发票",
      "tag": "单证",
      "note": "报关、计税、结汇的核心单据。品名、数量、金额、贸易术语必须与提单、箱单、信用证一致。"
    },
    {
      "g": "docs",
      "en": "Packing List (PL)",
      "cn": "装箱单",
      "tag": "单证",
      "note": "逐箱列数量、毛重、净重、体积、托盘数。订舱、报关、清关、验货都看它。"
    },
    {
      "g": "docs",
      "en": "Bill of Lading (B/L)",
      "cn": "提单",
      "tag": "单证",
      "note": "物权凭证 + 运输合同证明；收货人凭正本或电放提货。常见的「见提单副本付款」就是等它。"
    },
    {
      "g": "docs",
      "en": "Sea Waybill",
      "cn": "海运单",
      "tag": "单证",
      "note": "不可转让的运输单据，不是物权凭证；货到目的港直接放给记名收货人，适合已收全款或信任客户。"
    },
    {
      "g": "docs",
      "en": "Air Waybill (AWB)",
      "cn": "空运单",
      "tag": "单证",
      "note": "航空运输单据，不是物权凭证；收货人凭到货通知和身份证明提货。"
    },
    {
      "g": "docs",
      "en": "Certificate of Origin (CO)",
      "cn": "原产地证",
      "tag": "单证",
      "note": "证明货物原产国的单据；自贸协定优惠原产地证（如中国-东盟 Form E）可让客户减免进口关税。"
    },
    {
      "g": "docs",
      "en": "Insurance Policy",
      "cn": "保险单",
      "tag": "单证",
      "note": "货物运输险凭证。CIF / CIP 下由卖方投保，保额通常 110% 发票金额；写清险别与赔付地。"
    },
    {
      "g": "docs",
      "en": "Documentary Consistency",
      "cn": "单单一致",
      "tag": "单证",
      "note": "发票、箱单、提单、产地证、信用证之间，品名、数量、金额、日期、收发货人必须互相对得上；信用证项下尤其严格。"
    },
    {
      "g": "docs",
      "en": "Telex Release",
      "cn": "电放",
      "tag": "单证",
      "note": "发货人向船公司申请不再签发正本提单，凭电放信息直接提货。**收到全款或按约定确认到账后再办**，并让客户书面确认。"
    },
    {
      "g": "docs",
      "en": "Consignee",
      "cn": "收货人",
      "tag": "单证",
      "note": "提单/空运单上的收货方。信用证项下常写成「to order of issuing bank」，别直接写买家名字。"
    },
    {
      "g": "docs",
      "en": "Booking",
      "cn": "订舱",
      "tag": "物流",
      "note": "向船公司或货代预订舱位。订舱信写清品名、数量、箱型箱量、起运港/目的港、期望船期与是否电放，要回 booking confirmation / S/O。"
    },
    {
      "g": "docs",
      "en": "Cut-off / Closing",
      "cn": "截单截关",
      "tag": "物流",
      "note": "船公司截止提交提单资料（SI cut-off）与截止报关/截关的时间。错过只能等下一班船，排产前先问清。"
    },
    {
      "g": "docs",
      "en": "ETD / ETA",
      "cn": "预计离港 / 预计到达",
      "tag": "物流",
      "note": "Estimated Time of Departure / Arrival，都是**预计**时间，不等于实际；实际离港/到港看 ATD / ATA。常成对出现。"
    },
    {
      "g": "docs",
      "en": "ATD / ATA",
      "cn": "实际离港 / 实际到达",
      "tag": "物流",
      "note": "Actual Time of Departure / Arrival。船开或到港后的真实时间；提单上的 on board date 以实际装船日为准。"
    },
    {
      "g": "docs",
      "en": "Rollover",
      "cn": "甩柜",
      "tag": "物流",
      "note": "货被船公司推到下一班船。确认三件事：新船名航次、新 ETD、是否产生堆存/改配费用，并第一时间更新客户的 ETA。",
      "ex": "The carrier rolled our container to the next vessel; the new ETD is 25 May."
    },
    {
      "g": "docs",
      "en": "Demurrage",
      "cn": "滞箱费",
      "tag": "费用",
      "note": "集装箱在码头/堆场超过免费期产生的费用（进口端常见）。谁承担看合同与贸易术语，别默认是卖方。"
    },
    {
      "g": "docs",
      "en": "Detention",
      "cn": "滞箱使用费",
      "tag": "费用",
      "note": "集装箱提出码头后超过免费使用期产生的费用。和 Demurrage 是两段费用，常被合并说成「滞箱费」。"
    },
    {
      "g": "docs",
      "en": "Transshipment",
      "cn": "转运",
      "tag": "物流",
      "note": "中途换船。信用证规定 transshipment not allowed 时，要确认提单是否显示转运，否则会成不符点。"
    },
    {
      "g": "docs",
      "en": "FCL / LCL",
      "cn": "整箱 / 拼箱",
      "tag": "物流",
      "note": "FCL 一个柜子独用；LCL 与其他货拼柜，按体积或重量计费。小批量用 LCL 划算，但截关与到港时间更难控。"
    },
    {
      "g": "docs",
      "en": "Shipment Advice",
      "cn": "装船通知",
      "tag": "物流",
      "note": "发货后发给买方的通知：船名航次、提单号、ETD/ETA、单据清单。CIF 下买方凭它安排投保与清关。"
    },
    {
      "g": "expo",
      "en": "Trade Fair / Trade Show",
      "cn": "贸易展会",
      "tag": "展会",
      "note": "行业性 B2B 展览，如广交会、Light+Building。展前邀约、展中看样、展后跟进是一条完整链路。"
    },
    {
      "g": "expo",
      "en": "Booth / Stand",
      "cn": "展位",
      "tag": "展会",
      "note": "展商租用的展示位置。地址按「馆号 + 展位号」写，如 Booth 12.2 C18；邀约时顺手给一张展馆图。",
      "ex": "We will be at Booth 12.2 C18, Hall 12.2."
    },
    {
      "g": "expo",
      "en": "Hall",
      "cn": "展馆",
      "tag": "展会",
      "note": "大型展馆的分区。先确认客户在哪个馆，再约时间，避免对方跑错馆。"
    },
    {
      "g": "expo",
      "en": "Floor Plan",
      "cn": "展位图",
      "tag": "展会",
      "note": "展馆平面图，标着展位与通道。邀约里附展位号 + 截图，比只写「我们在 12 号馆」有用得多。"
    },
    {
      "g": "expo",
      "en": "Aisle",
      "cn": "通道",
      "tag": "展会",
      "note": "展位之间的过道。当面描述位置时常说「aisle C, next to the main entrance」。"
    },
    {
      "g": "expo",
      "en": "Organiser",
      "cn": "主办方",
      "tag": "展会",
      "note": "办展机构。展商证、展位搭建、会刊与观众登记都找它；展前确认布展与撤展时间。"
    },
    {
      "g": "expo",
      "en": "Exhibitor",
      "cn": "参展商",
      "tag": "展会",
      "note": "出展企业。参展商证（exhibitor badge）与观众证不同，展前要提前登记。"
    },
    {
      "g": "expo",
      "en": "Visitor / Buyer",
      "cn": "观众 / 买家",
      "tag": "展会",
      "note": "来逛展的采购方。真正有质量的是提前预约或带着项目来的 buyer，不是随手扫的 badge。"
    },
    {
      "g": "expo",
      "en": "Badge",
      "cn": "入场证 / 胸牌",
      "tag": "展会",
      "note": "观众注册证或展商证。很多展会扫描 badge 就能拿到联系人信息，是收集线索的主要方式。"
    },
    {
      "g": "expo",
      "en": "Brochure / Catalogue",
      "cn": "产品册 / 目录",
      "tag": "展会",
      "note": "展会发放的产品目录。纸质册子带得动就带，电子版留二维码；至少准备目标市场语言的版本。"
    },
    {
      "g": "expo",
      "en": "Sample",
      "cn": "样品",
      "tag": "展会",
      "note": "现场展示或留给客户的样品。提前按目标客户的型号备好，贴上标签与规格小卡。"
    },
    {
      "g": "expo",
      "en": "Mock-up",
      "cn": "展示样 / 模型样",
      "tag": "展会",
      "note": "主要用来看外观的样品，功能不一定完整。客户问「tested sample or mock-up?」时要诚实区分。"
    },
    {
      "g": "expo",
      "en": "Demo",
      "cn": "现场演示",
      "tag": "展会",
      "note": "功能演示，如无频闪、调光、调色演示。提前确认电源、桌面与演示道具，别等客户来了才插电。"
    },
    {
      "g": "expo",
      "en": "Lead",
      "cn": "潜在客户线索",
      "tag": "展会",
      "note": "展会上收集到的意向客户信息。按需求明确度分级（A/B/C），展后 48 小时内先跟进 A 类。"
    },
    {
      "g": "expo",
      "en": "Lead Scan / QR Code",
      "cn": "扫码留资",
      "tag": "展会",
      "note": "扫胸牌或二维码登记线索。扫码后当场备注客户问了什么、要了什么型号，比只存一个邮箱有用。"
    },
    {
      "g": "expo",
      "en": "Business Card",
      "cn": "名片",
      "tag": "展会",
      "note": "互换名片后当场在背面记下需求与下一步；回酒店当晚整理，别指望三天后的记忆。"
    },
    {
      "g": "expo",
      "en": "On-site Meeting / Booth Visit",
      "cn": "展位会议 / 展位拜访",
      "tag": "展会",
      "note": "约在展位上的 15–20 分钟短会。提前发议程、备好样品与报价，会议结束当场约定下一步。"
    },
    {
      "g": "expo",
      "en": "Factory Visit",
      "cn": "工厂参观",
      "tag": "拜访",
      "note": "邀请客户到工厂看产线、品控与样品间。提前确认行程、陪同人与演示工序，别让客户在会议室干坐。"
    },
    {
      "g": "expo",
      "en": "Post-show Follow-up",
      "cn": "展后跟进",
      "tag": "跟进",
      "note": "展会结束 48 小时内发出的感谢 + 资料 + 下一步。拖过一周，客户已经记不清你是谁了。"
    },
    {
      "g": "expo",
      "en": "Venue",
      "cn": "场馆",
      "tag": "展会",
      "note": "展会场馆或约见的酒店会议室。邀约里写清场馆名、地址与最近的地铁/停车入口。"
    },
    {
      "g": "calls",
      "en": "Conference Call",
      "cn": "电话会议",
      "tag": "会议",
      "note": "多人电话会议。提前发 dial-in 与议程；开场先点一次名，确认谁在线上。"
    },
    {
      "g": "calls",
      "en": "Video Call",
      "cn": "视频会议",
      "tag": "会议",
      "note": "Zoom / Teams 等视频会议。开场确认音频、画面能否看清，屏幕共享前先关掉通知。"
    },
    {
      "g": "calls",
      "en": "Dial-in",
      "cn": "拨入信息",
      "tag": "会议",
      "note": "会议拨入号码或链接。发会议邀请时把 dial-in、会议号、密码和备用链接一起给出。"
    },
    {
      "g": "calls",
      "en": "Meeting Invite",
      "cn": "会议邀请",
      "tag": "会议",
      "note": "日历邀请。写清时间（带时区）、时长、议程、参会人和会议链接；跨时区一定写两个时区。"
    },
    {
      "g": "calls",
      "en": "Agenda",
      "cn": "议程",
      "tag": "会议",
      "note": "会议要讨论的条目与顺序。会前发出去，会上按议程走，超时就把次要项移到下一次。"
    },
    {
      "g": "calls",
      "en": "Minutes / Meeting Notes",
      "cn": "会议纪要",
      "tag": "会议",
      "note": "会后记录结论、决定、待办与负责人。当天发出去让对方确认；「没写的等于没谈」。"
    },
    {
      "g": "calls",
      "en": "Action Item",
      "cn": "待办事项",
      "tag": "会议",
      "note": "会上确定的「谁、何时、做什么」。每条都要有 owner 和 deadline，会后邮件列出。"
    },
    {
      "g": "calls",
      "en": "Time Zone",
      "cn": "时区",
      "tag": "会议",
      "note": "跨时区约会议必须写清，如「10:00 CET / 16:00 CST」。用世界时钟或日历工具的时区换算，别心算。"
    },
    {
      "g": "calls",
      "en": "Hold",
      "cn": "稍等 / 别挂断",
      "tag": "电话",
      "note": "让对方在线等待。请求时说「Could you hold for a moment?」，回来先说「Thanks for holding」。"
    },
    {
      "g": "calls",
      "en": "Mute",
      "cn": "静音",
      "tag": "会议",
      "note": "视频/电话会议静音。发言前先解除静音；会议主持人开场提醒「please stay muted when not speaking」。"
    },
    {
      "g": "calls",
      "en": "Screen Share",
      "cn": "屏幕共享",
      "tag": "会议",
      "note": "视频会议里共享文档或 PPT。共享前关掉邮件、聊天与通知弹窗，只共享需要的窗口。"
    },
    {
      "g": "calls",
      "en": "Speaking",
      "cn": "我就是",
      "tag": "电话",
      "note": "接电话的人报出自己就是对方要找的人。「Speaking.」比「This is me.」自然得多。",
      "ex": "May I speak to Mr. Weber? — Speaking."
    },
    {
      "g": "calls",
      "en": "Break up",
      "cn": "声音断续",
      "tag": "电话",
      "note": "线路或网络不好导致声音断续。可以请对方重复：「You are breaking up — could you repeat that?」"
    },
    {
      "g": "calls",
      "en": "Call Back",
      "cn": "回电",
      "tag": "电话",
      "note": "稍后再打。留清谁打给谁、什么时间、打哪个号码；「I will call you back at 3 p.m. your time.」"
    },
    {
      "g": "calls",
      "en": "Reschedule",
      "cn": "改期",
      "tag": "会议",
      "note": "改会议或通话时间。给两个可选时段，比只问「when are you free?」更快定下来。"
    },
    {
      "g": "calls",
      "en": "Wrap up",
      "cn": "收尾总结",
      "tag": "会议",
      "note": "会议最后收口：回顾结论、确认待办、定下次时间。「Let me wrap up the key points before we finish.」"
    },
    {
      "g": "calls",
      "en": "Follow-up Email",
      "cn": "会后邮件",
      "tag": "会议",
      "note": "会后 24 小时内发出的纪要 + 附件 + 下一步。把口头确认的东西落到纸上，避免以后各说各话。"
    },
    {
      "g": "calls",
      "en": "Phone Small Talk",
      "cn": "通话寒暄",
      "tag": "电话",
      "note": "进入正题前的简短闲聊，如天气、旅途、时差。欧美习惯 1–2 句即可，别聊成家常。"
    },
    {
      "g": "calls",
      "en": "Voicemail",
      "cn": "语音留言",
      "tag": "电话",
      "note": "对方不在时的留言。说清姓名、公司、事由、回电号码，语速放慢，号码重复一遍。"
    },
    {
      "g": "calls",
      "en": "Put Through",
      "cn": "转接",
      "tag": "电话",
      "note": "把电话转给具体负责人。「Could you put me through to your purchasing manager?」"
    },
    {
      "g": "outreach",
      "en": "Prospecting",
      "cn": "寻找潜在客户",
      "tag": "开发",
      "note": "通过官网、展会名录、行业协会与 LinkedIn 筛选目标客户；先定画像，再找联系人。"
    },
    {
      "g": "outreach",
      "en": "Prospect",
      "cn": "潜在客户",
      "tag": "开发",
      "note": "可能成为客户的公司或个人，比 lead 更早一阶段：还没确认需求与预算。"
    },
    {
      "g": "outreach",
      "en": "Decision-maker",
      "cn": "决策人",
      "tag": "开发",
      "note": "有预算、有签字权的人。采购工程师、产品经理、老板是谁要分清楚；先找对人再谈产品。"
    },
    {
      "g": "outreach",
      "en": "Gatekeeper",
      "cn": "把关人 / 守门人",
      "tag": "开发",
      "note": "前台、助理、采购助理，负责把陌生邮件和电话挡在外面。对把关人客气，才有机会被转给决策人。"
    },
    {
      "g": "outreach",
      "en": "Pain Point",
      "cn": "痛点",
      "tag": "开发",
      "note": "客户业务里真实的困扰：成本高、交期不稳、认证不过、库存积压。开场先说痛点，比自我介绍有效。"
    },
    {
      "g": "outreach",
      "en": "Value Proposition",
      "cn": "价值主张",
      "tag": "开发",
      "note": "一句话说清「为什么选你」：可验证的数字、案例或差异点。别写「质量好、价格优、服务佳」。"
    },
    {
      "g": "outreach",
      "en": "Cold Email",
      "cn": "陌生开发信",
      "tag": "开发",
      "note": "第一次发给陌生联系人的邮件。短、具体、只提一个请求；三句话让对方愿意看下去。"
    },
    {
      "g": "outreach",
      "en": "Bounce",
      "cn": "退信",
      "tag": "开发",
      "note": "邮件被退回。硬退（地址不存在/域名错）换地址；软退（邮箱满、临时故障）可隔几天重试。"
    },
    {
      "g": "outreach",
      "en": "Opt-out / Unsubscribe",
      "cn": "退订",
      "tag": "合规",
      "note": "收件人明确表示不想再收开发邮件。必须尊重并写进排除名单；B2B 开发也要有退订路径。"
    },
    {
      "g": "outreach",
      "en": "Follow-up Sequence",
      "cn": "跟进序列",
      "tag": "跟进",
      "note": "首封之后的第 2/3/4 封。每次带新信息（案例、样品、交期更新），别只写「just following up」。"
    },
    {
      "g": "outreach",
      "en": "Touchpoint",
      "cn": "触点",
      "tag": "跟进",
      "note": "一次接触：邮件、电话、LinkedIn、展会见面都算。开发节奏按触点排，而不是按天数硬刷。"
    },
    {
      "g": "outreach",
      "en": "Objection",
      "cn": "异议",
      "tag": "谈判",
      "note": "客户提出的顾虑：价格高、已有供应商、现在没项目。先复述确认，再逐条回应；别急着反驳。"
    },
    {
      "g": "outreach",
      "en": "Referral",
      "cn": "转介绍",
      "tag": "开发",
      "note": "现有客户或合作伙伴介绍的潜在客户。信任度最高，成交周期通常最短；开口要转介绍要挑对时机。"
    },
    {
      "g": "outreach",
      "en": "Testimonial",
      "cn": "客户证言",
      "tag": "开发",
      "note": "客户对产品/服务的评价或案例。开发信里放一句真实的客户原话，比自夸十句有用。"
    },
    {
      "g": "outreach",
      "en": "Call to Action (CTA)",
      "cn": "行动号召",
      "tag": "开发",
      "note": "邮件结尾希望对方做的**具体**动作：回信确认、约 15 分钟通话、寄样。一封邮件只放一个 CTA。"
    },
    {
      "g": "outreach",
      "en": "Nurture",
      "cn": "客户培育",
      "tag": "跟进",
      "note": "对暂时没成交的客户持续提供新品、案例、节日问候，保持存在感；不急着每次都要订单。"
    },
    {
      "g": "outreach",
      "en": "Win-back",
      "cn": "客户唤醒",
      "tag": "跟进",
      "note": "重新激活沉默或流失客户。给一个新的理由（新品、降价、交期改善），别只问「最近好吗」。"
    },
    {
      "g": "outreach",
      "en": "Pipeline",
      "cn": "销售管道",
      "tag": "管理",
      "note": "从线索到成交的推进阶段与预计金额。周会看 pipeline，重点是卡在哪一步、下一步动作是什么。"
    },
    {
      "g": "outreach",
      "en": "Lead List",
      "cn": "线索名单",
      "tag": "管理",
      "note": "目标公司 + 联系人 + 邮箱 + 来源的清单。注明来源和开发状态（未联系/已联系/已回复/成交）。"
    },
    {
      "g": "outreach",
      "en": "Blacklist",
      "cn": "黑名单",
      "tag": "合规",
      "note": "明确不愿再联系、已退订或要求删除信息的对象。发信前先排除，避免骚扰投诉与域名信誉受损。"
    },
    {
      "g": "contract",
      "en": "Sales Contract",
      "cn": "销售合同",
      "tag": "合同",
      "note": "买卖双方权利义务的书面文件。与 PO、PI、报价单内容要一致；冲突时以合同约定为准。"
    },
    {
      "g": "contract",
      "en": "Terms and Conditions (T&C)",
      "cn": "条款与条件",
      "tag": "条款",
      "note": "合同或报价单背面的通用条款：付款、交期、质保、检验、违约、争议解决。签字前重点看这几条。"
    },
    {
      "g": "contract",
      "en": "Purchase Order (PO)",
      "cn": "采购订单",
      "tag": "订单",
      "note": "买方下单的正式文件。收到后逐项核对规格、数量、单价、交期、付款与条款；有出入先书面澄清再回签。"
    },
    {
      "g": "contract",
      "en": "Order Confirmation (OC)",
      "cn": "订单确认",
      "tag": "订单",
      "note": "卖方确认接单的文件，通常与回签的 PI 一起发；写清接受订单的条件与预计交期。"
    },
    {
      "g": "contract",
      "en": "Specification",
      "cn": "规格",
      "tag": "技术",
      "note": "产品技术参数与适用标准。作为合同附件时写清版本号与日期，避免后续各拿一版规格说事。"
    },
    {
      "g": "contract",
      "en": "Warranty",
      "cn": "质保",
      "tag": "质保",
      "note": "质量保证期与范围。写清起算日（发货日还是到货日）、年限、保什么不保什么（人为损坏、超规格使用）。"
    },
    {
      "g": "contract",
      "en": "Claim Period",
      "cn": "索赔期",
      "tag": "索赔",
      "note": "买方提出质量异议的期限。必须写清楚日历天数与起算日，如「到目的港后 15 天内书面提出」。"
    },
    {
      "g": "contract",
      "en": "AQL (Acceptable Quality Limit)",
      "cn": "可接受质量水平",
      "tag": "检验",
      "note": "抽样验收的质量尺度，常与 ISO 2859-1 配套。必须在合同里写清缺陷分级（致命/严重/轻微）与抽样方案。"
    },
    {
      "g": "contract",
      "en": "Pre-shipment Inspection",
      "cn": "出货前验货",
      "tag": "检验",
      "note": "装运前在工厂或仓库按标准抽检；可由客户或 SGS/BV/TÜV 等第三方执行。验货不通过别急着出货。"
    },
    {
      "g": "contract",
      "en": "Force Majeure",
      "cn": "不可抗力",
      "tag": "免责",
      "note": "天灾、疫情、战争、政府行为等不能预见不能避免的事件。条款要写通知义务、证明文件与持续多久可解除合同。"
    },
    {
      "g": "contract",
      "en": "Liquidated Damages (LD)",
      "cn": "约定违约金",
      "tag": "违约",
      "note": "预先约定的迟延赔偿，例如每迟一周赔订单额 0.3%、上限 5%。写明计算方式、上限与是否唯一救济。"
    },
    {
      "g": "contract",
      "en": "Indemnity",
      "cn": "赔偿 / 补偿",
      "tag": "违约",
      "note": "一方因违约或侵权给对方造成损失时的赔偿责任。注意是否设赔偿上限与除外情形。"
    },
    {
      "g": "contract",
      "en": "Governing Law",
      "cn": "适用法",
      "tag": "争议",
      "note": "合同受哪国/地区实体法管辖。和仲裁条款配套写；适用法与仲裁地可以不同，别混为一谈。"
    },
    {
      "g": "contract",
      "en": "Arbitration",
      "cn": "仲裁",
      "tag": "争议",
      "note": "把争议提交仲裁机构裁决（如 CIETAC、SIAC、HKIAC）。写清机构、规则、地点、语言与仲裁员人数。"
    },
    {
      "g": "contract",
      "en": "Jurisdiction",
      "cn": "管辖",
      "tag": "争议",
      "note": "法院或仲裁机构对争议的管辖权。和适用法是两件事：管辖解决「在哪审」，适用法解决「按什么法审」。"
    },
    {
      "g": "contract",
      "en": "Confidentiality / NDA",
      "cn": "保密 / 保密协议",
      "tag": "条款",
      "note": "不泄露对方的技术、价格、客户信息。开模、打样、给图纸前先签 NDA；写清保密期限与例外。"
    },
    {
      "g": "contract",
      "en": "Amendment / Variation",
      "cn": "变更",
      "tag": "条款",
      "note": "对已签合同内容的修改（规格、数量、交期、价格）。必须双方书面确认才生效，邮件确认也算书面，但要留档。"
    },
    {
      "g": "contract",
      "en": "Termination",
      "cn": "终止",
      "tag": "条款",
      "note": "合同提前结束的条件与后果。写清谁可终止、需提前多久通知、已履行部分怎么结算。"
    },
    {
      "g": "contract",
      "en": "Breach of Contract",
      "cn": "违约",
      "tag": "违约",
      "note": "不履行或不完全履行合同义务。对应救济包括要求履行、赔偿损失、支付违约金、解除合同。"
    },
    {
      "g": "contract",
      "en": "Acceptance",
      "cn": "验收",
      "tag": "检验",
      "note": "买方确认货物符合约定。验收标准、地点、期限与「逾期未提异议视为接受」要写清。"
    },
    {
      "g": "culture",
      "en": "Directness",
      "cn": "直接程度",
      "tag": "沟通",
      "note": "有的文化直说「No」，有的用委婉说法。同一句话按对象调档：对德国客户直给结论，对日本、东南亚客户多留余地。"
    },
    {
      "g": "culture",
      "en": "High-context",
      "cn": "高语境",
      "tag": "沟通",
      "note": "信息藏在语境、关系与语气里（如日本、阿拉伯、拉美）。要听懂言外之意，也要会读沉默与「再研究一下」。"
    },
    {
      "g": "culture",
      "en": "Low-context",
      "cn": "低语境",
      "tag": "沟通",
      "note": "信息靠字面说清楚（如德国、美国、北欧）。邮件直接、结论先行、少客套；别指望对方猜你的意思。"
    },
    {
      "g": "culture",
      "en": "Face",
      "cn": "面子",
      "tag": "关系",
      "note": "公开批评会让对方失面子，也会让合作卡住。负面反馈尽量私下说，对事不对人。"
    },
    {
      "g": "culture",
      "en": "Saving Face",
      "cn": "给台阶",
      "tag": "关系",
      "note": "用「可能是我理解错了」「也许我这边信息不全」等方式让对方不丢面子地接受纠正。"
    },
    {
      "g": "culture",
      "en": "Small Talk",
      "cn": "寒暄",
      "tag": "关系",
      "note": "进入正题前的闲聊。英美先聊天气、旅途；中东、拉美先问家人健康；德国、北欧可短一些。"
    },
    {
      "g": "culture",
      "en": "Relationship First",
      "cn": "先关系后生意",
      "tag": "关系",
      "note": "中东、拉美、东南亚很多客户先建立信任再谈条款。第一次见面别急着报价单，先让对方了解你和公司。"
    },
    {
      "g": "culture",
      "en": "Task First",
      "cn": "先任务后关系",
      "tag": "沟通",
      "note": "德国、北欧、美国偏任务导向：会议直奔议题、按时结束、纪要落到纸面。寒暄太多反而显得不专业。"
    },
    {
      "g": "culture",
      "en": "Hierarchy",
      "cn": "层级",
      "tag": "关系",
      "note": "对上级、长辈用头衔与敬语。日韩、中东、东南亚尤其重视层级；发邮件先抄送对接人，别越级。"
    },
    {
      "g": "culture",
      "en": "Title / First Name",
      "cn": "头衔 / 直呼名字",
      "tag": "称呼",
      "note": "第一次联系用 Mr./Ms. + 姓氏；英美客户熟了可直呼 First Name，德日中东客户在对方主动说之前别贸然改口。"
    },
    {
      "g": "culture",
      "en": "Deadlines",
      "cn": "截止期",
      "tag": "时间",
      "note": "有的文化把截止期当硬承诺（德国、美国），有的当目标（拉美、中东、部分东南亚）。答应前先确认口径，并留缓冲。"
    },
    {
      "g": "culture",
      "en": "Silence",
      "cn": "沉默",
      "tag": "沟通",
      "note": "通话或会议里的沉默可能是思考、不同意或等翻译。别急着填满；问一句「Would you like me to go through it again?」"
    },
    {
      "g": "culture",
      "en": "Understatement",
      "cn": "轻描淡写",
      "tag": "英式",
      "note": "英式表达常把问题说轻：「not quite ideal」往往就是「有问题」，「a bit tight」可能是「来不及」。听语气与程度词。"
    },
    {
      "g": "culture",
      "en": "Yes / No",
      "cn": "是与否",
      "tag": "沟通",
      "note": "有的文化很少直接说 No（日本、东南亚、印度部分场合）。「可能有点难」「我们再看看」通常就是拒绝，别当成同意。"
    },
    {
      "g": "culture",
      "en": "Ramadan",
      "cn": "斋月",
      "tag": "节日",
      "note": "伊斯兰历九月，白天禁食。中东客户白天响应变慢、会议尽量避开午餐时间；约会议提前问对方方便时段。"
    },
    {
      "g": "culture",
      "en": "Lunar New Year",
      "cn": "农历新年",
      "tag": "节日",
      "note": "中国及东南亚华人市场春节前后放假 1–2 周，工厂停工、货代截单提前。出货排期要把这段时间算进去。"
    },
    {
      "g": "culture",
      "en": "Golden Week",
      "cn": "黄金周",
      "tag": "节日",
      "note": "日本 5 月初与 10 月初的连休，客户与船公司都可能放假。出访、催回复与订舱尽量避开。"
    },
    {
      "g": "culture",
      "en": "Diwali",
      "cn": "排灯节",
      "tag": "节日",
      "note": "印度重要节日，通常在 10–11 月，前后有几天假期。发祝福、排交期前先确认当年日期。"
    },
    {
      "g": "culture",
      "en": "Holiday Season",
      "cn": "圣诞新年假期",
      "tag": "节日",
      "note": "欧美 12 月中到 1 月初假期集中，客户审批与货代操作都变慢。年底出货要提前确认截关与到港安排。"
    },
    {
      "g": "culture",
      "en": "Gift Giving",
      "cn": "送礼",
      "tag": "礼节",
      "note": "不同市场送礼习惯不同：亚洲、中东可带带公司标识的小礼品，注意不当面拆、避开酒精与敏感图案；欧美不少公司有收礼上限。"
    }
  ]
};
