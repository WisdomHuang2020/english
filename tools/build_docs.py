# -*- coding: utf-8 -*-
"""Topic 07 单证与物流（/docs/）：10 页（首页 + 5 模块 + 模板 + 句式 + 清单 + 自测）。
运行：python tools/build_docs.py
"""
import topiclib as T
from topiclib import h2, p, table, steps, mail, callout, cards

CFG = dict(
    key='docs', dir='docs', home='/docs/',
    brand_sub='外贸英语 · 单证物流',
    nav=[
        ('/', '首页'), ('/docs/', '单证物流'), ('/docs/templates', '模板库'),
        ('/docs/phrases', '句式库'), ('/contracts/', '合同条款'), ('/email/', '邮件英语'),
        ('/outreach/', '开发跟进'), ('/docs/checklist', '检查清单'), ('/docs/quiz', '自测'),
    ],
    foot_desc='外贸英语学习站。六个主题分别管写（邮件）、见面（展会）、连线（电话会议）、第一封信（开发跟进）、白纸黑字（合同条款）与跨文化分寸；主题七《单证与物流》管「货出去、单回来、钱到账」：七种单证、审证与改证、订舱与延误、商检认证、短装破损与理赔。',
    foot_nav=[
        ('/', '首页'), ('/docs/', '单证与物流'), ('/docs/paperwork', '单证清单'),
        ('/docs/lc', '信用证审证'), ('/docs/booking', '订舱与延误'), ('/docs/compliance', '商检与认证'),
        ('/docs/claims', '短装破损理赔'), ('/docs/templates', '模板库'), ('/docs/phrases', '句式库'),
        ('/docs/checklist', '检查清单'), ('/docs/quiz', '自测'), ('/email/', '邮件英语'),
        ('/contracts/', '合同条款'), ('/culture/', '跨文化沟通'), ('/outreach/', '开发跟进'),
        ('/glossary/', '行业词汇'), ('/docs/#faq', '常见问题'),
    ],
    foot_notes=[
        '内容基础：单证与物流英语参考《商务英语常用术语释义》《商务英语实战精选》《Guide to Good Business Communications》《英文商务邮件必备表达》与公开的承运、银行与认证规则说明。例句中的公司、船名、单号、金额与日期均为虚构，仅作写法演示。',
        '规则提示：提单条款、信用证惯例（UCP 600）、目的港费用与各认证（CE / UKCA / UL / RoHS / REACH / FCC 等）要求会更新，实务请以承运人、开证行、认证机构与进口国最新公告为准；站内内容为写作与沟通参考，不构成法律、合规或运输意见。',
    ],
)


def b(s):
    return '<span class="bad">%s</span>' % s


def g(s):
    return '<span class="good">%s</span>' % s


def errs(id_, num, title, rows):
    return h2(id_, num, title) + table(['别写 / 别说', '改成', '为什么'], rows)


# =====================================================================  首页
def build_home():
    pr = cards([
        (None, 'Principle 01', '单据是「对的」，不是「好看的」',
         '提单、发票、箱单、信用证之间<strong>对得上</strong>：品名、数量、金额、毛净重、港口、日期。一处不一致，银行可以拒付，海关可以扣货。', None),
        (None, 'Principle 02', '时间点写在邮件里',
         '截关日、截单日、ETD、交单期、有效期——跟货代和银行沟通时，每个时间点都<strong>带日期与地名</strong>，不用「尽快」「马上」。', None),
        (None, 'Principle 03', '先留证据，再谈责任',
         '短装、破损、延误：先保留照片、签收备注、封条号与书面通知，再谈谁付。<strong>证据链比索赔信更重要</strong>。', None),
    ], 3)

    five = steps([
        ('装船前：把单证备齐', 'PI / CI / PL / 原产地证 / 保险单 / 检验证书，逐项对照信用证或合同要求；品名、数量、金额、毛净重先对齐。'),
        ('审证：三道关', '金额与公差、最迟装运期与有效期、单证条款与软条款。发现改的，在开证前或收到后 2 个工作日内提改证。'),
        ('订舱与出运：守住截关', '拿到 S/O 后核对柜型、截单、截关；SI 与 VGM 按时提交；遇甩柜第一时间要新船期与书面通知。'),
        ('交单：一次做对', '按证交单，交单期前 5 个工作日备齐；不符点当天沟通：改单重交、弃权接受，还是带不符点议付。'),
        ('到货与理赔：证据先行', '卸货前拍柜门封条，签收单加备注，48 小时内发书面异议；按短装 / 破损走补货、折价或保险索赔。'),
    ])

    mods = cards([
        ('/docs/paperwork', 'Module 01', '单证清单', '七种单证：谁出、给谁、起什么作用；单单一致核对表；提单三种放单方式与改单。', '<span class="badge badge--live">15 分钟</span>'),
        ('/docs/lc', 'Module 02', '信用证审证', '审证 10 项、八个常见不符点、改证请求范文、交单与不符点处理三条路。', '<span class="badge badge--live">15 分钟</span>'),
        ('/docs/booking', 'Module 03', '订舱与延误', '截单、截关、ETD、ETA 四个时间点；订舱信写法；甩柜与延误通知；滞箱费与附加费。', '<span class="badge badge--live">15 分钟</span>'),
        ('/docs/compliance', 'Module 04', '商检与认证', 'CE / UKCA / UL / RoHS / REACH / FCC 六证速查；客户问「有没有证」的三种答法；送检流程。', '<span class="badge badge--live">12 分钟</span>'),
        ('/docs/claims', 'Module 05', '短装、破损与理赔', '证据链三件套；短装怎么算；破损找承运人还是保险；索赔函 4 要素。', '<span class="badge badge--live">15 分钟</span>'),
    ], 3)

    docmap = table(['单证', '谁出', '给谁', '作用', '最容易出的错'], [
        ['<b>PI 形式发票</b>', '卖方', '买方', '付款 / 开证依据', '条款与最终合同不一致'],
        ['<b>CI 商业发票</b>', '卖方', '买方 / 银行 / 海关', '结汇、报关、计税', '金额与信用证差一分都不行'],
        ['<b>PL 装箱单</b>', '卖方', '买方 / 货代 / 海关', '点数、理货、清关', '毛净重与提单不一致'],
        ['<b>B/L 提单</b>', '船公司 / 货代', '卖方 → 买方', '物权凭证、提货', '抬头、通知方、品名写错'],
        ['<b>CO / Form E 原产地证</b>', '贸促会 / 海关', '买方 / 进口海关', '关税优惠、原产地', '品名与发票不完全一致'],
        ['<b>保险单</b>', '保险公司', '买方（CIF 下卖方代办）', '货损索赔凭证', '签发日晚于装运日 / 险别不足'],
        ['<b>检验证书</b>', '第三方机构', '买方 / 银行', '质量、数量证明', '不是信用证要求的出证方'],
    ])

    faq = cards([
        (None, 'FAQ', '电放提单和正本提单怎么选？',
         '新客户、全款前：正本提单（凭单放货）更稳；老客户、付款已完成、或交期紧：可以电放（telex release）。无论哪种，写清一句 <span class="en">Please confirm in writing that the balance has been received before release.</span>', None),
        (None, 'FAQ', '客户说「单证不重要，先发货」怎么办？',
         '你可以先排产，但单证得同步做。缺少一份证书，目的港可能扣货、罚款，最后都算到货款里。可以回：<span class="en">We can arrange shipment as planned; may I just confirm the document list so we don\'t face customs delays at your end?</span>', None),
        (None, 'FAQ', '信用证审证，最先看什么？',
         '三个格子：<strong>金额与公差</strong>、<strong>最迟装运期</strong>、<strong>有效期与交单地</strong>。这三项任何一个对不上，后面单证做得再漂亮也可能拒付。', None),
        (None, 'FAQ', '货代说「甩柜了」要付滞箱费吗？',
         '先要书面甩柜通知与新船期，再看滞箱费（Detention）是谁造成的：因为船公司超舱甩柜，费用通常不应由发货人承担。回一句：<span class="en">Could you confirm in writing the reason for the rollover and confirm that detention and demurrage will not be charged to us?</span>', None),
        (None, 'FAQ', '客户问「有没有 CE」，没有怎么办？',
         '三种回答，别混：<strong>已有</strong>（发证号 + 报告）、<strong>自我声明可做 / 在办</strong>（给预计时间）、<strong>做不了 / 该型号不适用</strong>（给替代）。不要在没有证书时说「有的」。', None),
        (None, 'FAQ', '到货破损，找承运人还是找保险？',
         '两条线都能走，但顺序不同：先保<strong>证据</strong>（柜门封条照片、签收备注、POD、照片），48 小时内书面通知承运人/货代，同时通知保险公司。CIF 下卖方投保，受益人通常是买方——按保险单上的条款办。', None),
    ], 2)

    main = """  <section class="hero">
    <div class="shell">
      <p class="eyebrow">主题七 · 单证与物流</p>
      <h1>货出去、单回来、<br /><em>钱到账</em>的那套英语</h1>
      <p class="lead">
        你这一侧：提单、货代、信用证、报关；那一侧：客户、银行、保险、海关。
        <strong>单证之间对得上、时间点写清楚、证据先留住</strong>，这笔货才算走完。
        五个模块从七种单证开始，过审证与改证、订舱与甩柜、商检与认证，最后落到短装、破损与理赔。
      </p>
      <div class="hero-actions">
        <a class="btn" href="/docs/paperwork">从「单证清单」开始 →</a>
        <a class="btn btn--ghost" href="/docs/phrases">60 条单证物流句式</a>
        <a class="btn btn--ghost" href="/contracts/terms">先查 30 条术语</a>
      </div>
      <div class="stats">
        <div class="stat"><b>5</b><span>模块</span></div>
        <div class="stat"><b>8</b><span>模板</span></div>
        <div class="stat"><b>60</b><span>句式</span></div>
        <div class="stat"><b>8</b><span>情景自测</span></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>三条单证原则</h2>
        <span class="hint">货、单、款三件事，靠单据连在一起</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>一票货的五步</h2>
        <span class="hint">从备单到理赔，按时间顺序排</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>五个模块</h2>
        <span class="hint">按「装船前 → 交单 → 运输 → 认证 → 到货后」排</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>七种单证：一表看完</h2>
        <span class="hint">谁出、给谁、干什么；详细见 <a href="/docs/paperwork">模块 01</a></span>
      </div>
      %s
    </div>
  </section>

  <section class="section" id="faq">
    <div class="shell">
      <div class="section-head"><h2>常见问题</h2></div>
      %s
    </div>
  </section>

  <section class="section section--tight">
    <div class="shell">
      <div class="callout">
        <span class="co-title">下一步</span>
        建议按 01 → 05 的顺序看。每个模块读完，去 <a href="/docs/templates">8 份单证物流模板</a> 找对应那封改一遍，
        <a href="/docs/phrases">60 条句式</a> 过两遍；出运前用 <a href="/docs/checklist">10 项清单</a> 逐项打勾，
        最后做 <a href="/docs/quiz">8 题情景自测</a>。
      </div>
    </div>
  </section>
""" % (pr, five, mods, docmap, faq)
    T.write('docs/index', T.doc(CFG, '/docs/', '单证与物流 · 外贸英语学习站',
        '外贸英语主题七：七种单证（PI/CI/PL/B/L/CO/保险/检验）、信用证审证与不符点、订舱截关与甩柜延误、CE/RoHS/UL 等认证答复、短装破损与理赔；5 模块、8 模板、60 句式、10 项清单与 8 题自测。', main))


# =====================================================================  M1 单证清单
def build_paperwork():
    toc = [('map', '七种单证'), ('match', '单单一致'), ('bl', '提单与改单'), ('send', '交单与寄单'), ('errors', '中式纠错'), ('check', '装船前 5 对')]
    secs = []
    secs.append(h2('map', '01', '七种单证：谁出、给谁、起什么作用') + table(['单证', '英文', '谁出', '给谁', '作用'], [
        ['<b>形式发票</b>', '<span class="en">Proforma Invoice (PI)</span>', '卖方', '买方 / 银行', '付款与开证依据，订单确认'],
        ['<b>商业发票</b>', '<span class="en">Commercial Invoice (CI)</span>', '卖方', '买方 / 银行 / 海关', '结汇、报关、计税核心单据'],
        ['<b>装箱单</b>', '<span class="en">Packing List (PL)</span>', '卖方', '买方 / 货代 / 海关', '箱数、数量、毛净重、体积'],
        ['<b>提单</b>', '<span class="en">Bill of Lading (B/L)</span>', '船公司 / 货代', '卖方 → 买方（可转让）', '运输合同证明 + 物权凭证'],
        ['<b>原产地证</b>', '<span class="en">Certificate of Origin / Form E</span>', '贸促会 / 海关', '买方 / 进口海关', '原产地证明、关税优惠'],
        ['<b>保险单</b>', '<span class="en">Insurance Policy</span>', '保险公司', '买方（CIF/CIP 下卖方代办）', '货物运输风险索赔凭证'],
        ['<b>检验证书</b>', '<span class="en">Inspection Certificate</span>', '第三方检验机构', '买方 / 银行', '质量、数量或监装证明'],
    ]) + callout('tip', '只记一句', 'PI 管「要先付」，CI 管「要收钱」，PL 管「里面装了什么」，B/L 管「货是谁的」，CO 管「从哪来的」，保险单管「坏了赔」，检验证书管「合格」。'))
    secs.append(h2('match', '02', '单单一致：这六个字段必须四份文件对得上') + table(['字段', 'CI', 'PL', 'B/L', 'CO'], [
        ['<b>品名 / 描述</b>', '完整型号与规格', '同一品名（可分箱号）', '与 CI 完全一致（不加不可「see attached」）', '同 CI'],
        ['<b>数量</b>', '1,000 pcs', '1,000 pcs（每箱 20 pcs × 50 箱）', '1,000 pcs', '1,000 pcs'],
        ['<b>毛重 / 体积</b>', '如写须与 PL 一致', '毛重 480 kg / 净重 450 kg', '毛重 480 kg', '不适用'],
        ['<b>金额</b>', 'USD 12,400.00', '不适用', '不适用', '可写发票号'],
        ['<b>港口与路线</b>', 'Ningbo → Hamburg', '—', 'Port of loading: Ningbo; Port of discharge: Hamburg', '—'],
        ['<b>日期</b>', '签发日早于或等于装运日', '同 CI', 'On board date = 装运日', '签发日 ≤ 装运日'],
    ]) + callout('warn', '一个最常见的拒付原因', '发票上品名写 <span class="en">LED panel 36W</span>，提单上写 <span class="en">LED lighting fixture</span>——银行比对时就是不符点。信用证下的品名、包装、唛头，一律照抄证上的措辞。'))
    secs.append(h2('bl', '03', '提单：三种放单方式与改单请求') + table(['方式', '怎么运作', '什么时候用', '注意'], [
        ['<b>正本提单 Original</b>', '三正三副；凭正本提货', '新客户、尾款未清', '寄单用快递并留单号；丢单补发要保函'],
        ['<b>电放 Telex Release</b>', '装货港船公司收到全套正本后通知目的港放货', '全款已收、客户急提柜', '必须书面确认到账后才放货'],
        ['<b>海运单 Sea Waybill</b>', '记名收货人，凭身份提货，不可转让', '长协客户、预付全款', '不是物权凭证，货权控制弱'],
    ]) + mail(
        [('Request', '修改提单草稿'), ('Subject', 'B/L draft amendment — BL-2026-0418'), ('Reason', '装船后 1 天内提，避免改单费与滞港')],
        ['Dear Nexus Logistics team,',
         'Thanks for sending the B/L draft (BL-2026-0418). Please amend the following before issuing the final original:',
         '1. Consignee: change "Weber Retail" to "Weber Retail GmbH, Hamburg, DE".<br />2. Description: change "LED panel 36W" to "LED panel 36W, model BL-P36-40K", exactly as per the commercial invoice.<br />3. Port of discharge: Hamburg, Germany.',
         'All other particulars remain unchanged. Could you confirm the corrected draft and the expected issue date by 12:00 on 21 May?',
         'Best regards,<br />Lin Tao · Brightline Lighting'],
        '改单请求写三样：改哪一栏、原文改成什么、期望确认时间。不写「请改一下提单」这种没有具体项的请求。'))
    secs.append(h2('send', '04', '交单与寄单：一份格式固定的 cover letter') + steps([
        ('船开后当天', '拿 B/L 正本或副本；核对品名、数量、毛净重与你方 CI / PL 完全一致。'),
        ('按证备单', 'CI、PL、B/L、CO / 保险单、检验证书，逐项对照信用证或合同清单；注意交单期。'),
        ('寄单信', '一页列出随附单证名称与份数、发票号、金额、贸易术语、船名航次、ETA，请对方签收确认。'),
        ('留底', '所有单据扫描存档；快递单号、签收人、日期记入追踪表。'),
    ]) + mail(
        [('Subject', 'Documents for PI-2026-0418 · Inv. No. BL-2026-0418 · 1,000 pcs 36W panel'), ('Encl.', '5 份单据（清单见正文）')],
        ['Dear Anna,',
         'Please find enclosed the shipping documents for PI-2026-0418, 1,000 pcs of the 36W LED panel, invoice no. BL-2026-0418, USD 12,400.00 FOB Ningbo, Incoterms® 2020:',
         '1. Commercial Invoice (3 originals)<br />2. Packing List (3 originals)<br />3. Bill of Lading (3 originals, 3 copies) — vessel MV Ninghai 042E, ETD Ningbo 20 May, ETA Hamburg 18 June<br />4. Certificate of Origin (1 original)<br />5. Insurance Policy (1 original)',
         'Please confirm receipt by return email, and let us know at once if anything is missing or needs to be corrected.',
         'Best regards,<br />Lin Tao · Brightline Lighting'],
        '寄单信就是一份「交货清单」：对方拿到什么、几点要确认。单据没到，责任就在国际快递和格式上。'))
    secs.append(errs('errors', '05', '中式纠错：单证', [
        [b('Please see the attached documents, you will know everything.'), g('Please find enclosed five documents for PI-2026-0418: CI, PL, B/L, CO and insurance policy — detailed in the list below.'), '不写「看附件就知道了」；单证信要逐项列清单'],
        [b('The B/L description can be a little different from the invoice.'), g('Please amend the B/L description to "LED panel 36W, model BL-P36-40K", exactly as per the commercial invoice.'), '信用证/清关下，品名差一点就是不符点或查验'],
    ]))
    secs.append(h2('check', '06', '装船前 5 对') + callout('tip', '5 个「对得上」', '① 品名与型号：CI = PL = B/L = CO；② 数量：CI = PL = B/L；③ 毛净重：PL = B/L；④ 金额与币种：CI = 信用证；⑤ 装运港 / 目的港 / 船名航次：B/L = CI = 信用证。'))
    T.module_page(CFG, 'paperwork', title='单证清单：七种单证、单单一致与提单改单 · 外贸英语学习站',
        desc='外贸七种单证（PI、CI、PL、B/L、CO/Form E、保险单、检验证书）谁出给谁；单单一致六个字段；提单三种放单方式；改单与寄单信范文。',
        eyebrow='模块 01 · 单证与物流', h1='单证清单', toc=toc, secs=secs,
        lead='一笔货要走的单证有七种：<strong>PI、CI、PL、B/L、CO 或 Form E、保险单、检验证书</strong>。每一个都要回答「谁出、给谁、起什么作用」，更要回答「和其他单据对得上吗」。这一步做对，后面的银行审单与目的港清关都会轻松。',
        prev=('/docs/', '主题首页'), next_=('/docs/lc', '信用证审证'))


# =====================================================================  M2 信用证审证
def build_lc():
    toc = [('check', '审证 10 项'), ('discrep', '八个不符点'), ('amend', '改证请求'), ('present', '交单与不符点'), ('errors', '中式纠错'), ('order', '审证的顺序')]
    secs = []
    secs.append(h2('check', '01', '审证 10 项：开证前审一遍，收到后 2 天内再审一遍') + table(['项', '看什么', '风险信号'], [
        ['<b>1 开证行</b>', '是否可接受、国家/信用风险', '小银行、高风险地区：要求保兑 confirm'],
        ['<b>2 类型与兑付</b>', '<span class="en">irrevocable / at sight / available with … by payment</span>', '可撤销、承兑/远期超出约定'],
        ['<b>3 金额与公差</b>', '币种、金额、±% 溢短装', '金额与合同差、没有公差'],
        ['<b>4 货物描述</b>', '品名、型号、规格是否与合同/单证可一致', '描述过于复杂无法照抄'],
        ['<b>5 单证要求</b>', '每种单证的份数、出证方、内容要求', '要求申请人出具或会签的证书（软条款）'],
        ['<b>6 最迟装运期</b>', '是否可行，留缓冲', '比合同短、比排产早'],
        ['<b>7 有效期与交单期</b>', '到期日；装运后多少天交单（通常 21 天内）', '有效期在装运日之前；交单期过短（如 5 天）'],
        ['<b>8 交单地点</b>', '是否在受益人所在国', '要求在国外交单：在途过期风险'],
        ['<b>9 分批与转运</b>', '是否允许 <span class="en">partial shipment / transshipment</span>', '不允许转运但有中转'],
        ['<b>10 费用</b>', '开证行以外的费用由申请人承担', '<span class="en">all charges inside China for beneficiary</span> 可争'],
    ]))
    secs.append(h2('discrep', '02', '八个最常见的不符点及避法') + table(['不符点', '典型原因', '怎么避'], [
        ['<b>迟装运</b>', '船期晚于证上 <span class="en">latest shipment date</span>', '订舱前先看证；赶不上就申请改证（展期）'],
        ['<b>迟交单</b>', '装运后凑单超过交单期', '交单期前 10 天备单；先交单后等原件'],
        ['<b>发票金额超证</b>', '货量多、运费没计入或漏扣', '开证时写 ±5% 公差；发票金额≤证额'],
        ['<b>品名描述不一致</b>', '发票与证的描述用词不同', '信用证下手打描述，一字不差；不简写'],
        ['<b>保险单日期晚于装运日</b>', '开船了才去投保', '船期确认当天投保；保险单日期 ≤ 装运日'],
        ['<b>提单抬头 / 通知方不符</b>', '直接写买方名字而非证上要求', '按证上 <span class="en">consigned to order of … / notify …</span> 出稿'],
        ['<b>运输单据未背书</b>', '提单背面漏签', '核对证上 <span class="en">blank endorsed / endorsed to order of</span>'],
        ['<b>缺单据或份数不足</b>', '漏寄证书或份数少一张', '按证做 checklist，逐项打勾再交单'],
    ]))
    secs.append(h2('amend', '03', '改证请求：一封邮件说清改什么') + mail(
        [('Subject', 'L/C advice — amendment requested for L/C No. LC-2026-0418'), ('Timing', '收到证后 2 个工作日内；开证前一并核对最佳')],
        ['Dear Anna,',
         'Thank you for arranging L/C No. LC-2026-0418 for USD 12,400.00. We have reviewed the credit and would ask for the following amendments:',
         '1. Clause 44C (Latest shipment date): extend from 15 May 2026 to 31 May 2026.<br />2. Clause 46A: the inspection certificate should be issued by an independent inspection company (e.g. SGS), not by the applicant.<br />3. Clause 31D (Expiry place): the credit should be available for negotiation in China.',
         'Besides the above, all terms of LC-2026-0418 remain unchanged. Could you please confirm once the amendment is issued, so we can plan the shipment accordingly?',
         'Best regards,<br />Lin Tao · Brightline Lighting'],
        '改证请求三件事：引用条款号、写清「改什么」与「改后是什么」、请对方确认修改后的版本。不要只说 <span class="en">Please change the L/C</span>。'))
    secs.append(h2('present', '04', '交单与不符点处理：三条路') + table(['情形', '可以怎么做', '谁承担'], [
        ['<b>还没交单就发现不符点</b>', '改单重做（发票重打、提单改单），在交单期内交', '自己，改单费通常低'],
        ['<b>交单后被开证行拒付</b>', '请开证行联系申请人接受不符点（waiver）；同时准备改单重交', '申请人是否同意；说明理由'],
        ['<b>不符点很小、时间又紧</b>', '带不符点议付（with recourse）或凭保函议付', '议付行可追索；保函由卖方银行承担'],
        ['<b>证我没法履约（赶不上/船期）</b>', '提前申请展期 / 改证，留出船期缓冲', '越早提改证越便宜'],
    ]) + mail(
        [('Subject', 'Re: Discrepancy request — L/C No. LC-2026-0418'), ('Points', '被拒付时先发信沟通，不要沉默')],
        ['Dear Sirs,',
         'We have received your notice of discrepancy dated 24 May 2026 regarding the insurance policy date. We are arranging a corrected policy dated 19 May and will represent documents within the credit validity.',
         'In the meantime, could you please advise whether the applicant would accept a waiver so that payment is not further delayed? We will keep you updated by 26 May.',
         'Yours faithfully,<br />Lin Tao · Brightline Lighting'],
        '收到拒付先冷静：① 问自己能不能在交单期内改单；② 同时请银行沟通接受不符点；③ 保持书面记录。时间来得及，就自己改。'))
    secs.append(errs('errors', '05', '中式纠错：审证', [
        [b('Please change the L/C, we can not accept it.'), g('We would ask for the following amendments to LC-2026-0418: clause 44C latest shipment date extended to 31 May; clause 46A inspection certificate issued by an independent company; clause 31D expiry for negotiation in China.'), '改证要具体到条款号与改后的文字，银行才动作快'],
        [b('The insurance policy date is not important.'), g('Please note that the insurance policy must be dated on or before the shipment date; the current draft shows 21 May against a B/L date of 20 May.'), '保险单日期晚于装运日是不符点，不是小事'],
    ]))
    secs.append(h2('order', '06', '审证的顺序：先看三个筛子') + steps([
        ('先看三个「筛子」', '金额与币种、最迟装运期、有效期与交单地——这三个不对，其他都不用看。'),
        ('再看单证要求', '每种单证：谁出、出什么内容、份数多少。遇到「applicant 出具/会签」立刻标红。'),
        ('最后看细节', '分批与转运、包装、唛头、费用条款。整理成一张表发邮件请对方确认。'),
    ]))
    T.module_page(CFG, 'lc', title='信用证审证：10 项、不符点与改证请求 · 外贸英语学习站',
        desc='外贸信用证审证：开证前/后 10 个审核要点、八个常见不符点避法、改证请求范文、交单后被拒付的三条路与回复邮件，附审证顺序。',
        eyebrow='模块 02 · 单证与物流', h1='信用证审证', toc=toc, secs=secs,
        lead='信用证的英文句子多，但真正决定能否收到钱的只有三件事：<strong>金额、装运期、有效期与交单期</strong>。审证就是在这三件事上找不一致；找到了，用一封具体的改证请求把它改成你能做的。',
        prev=('/docs/paperwork', '单证清单'), next_=('/docs/booking', '订舱与延误'))


# =====================================================================  M3 订舱与延误
def build_booking():
    toc = [('cutoff', '四个时间点'), ('booking', '订舱信结构'), ('delay', '甩柜与延误'), ('fees', '滞箱费与附加费'), ('errors', '中式纠错'), ('tip', '四句确认')]
    secs = []
    secs.append(h2('cutoff', '01', '四个时间点：截单、截关、ETD、ETA') + table(['时间点', '英文', '是什么', '错过会怎样'], [
        ['<b>截单</b>', '<span class="en">SI cutoff / VGM cutoff</span>', '提交提单信息的截止时间', '交不上 → 不能装船；补交要改配'],
        ['<b>截关</b>', '<span class="en">closing / port cutoff</span>', '重箱进港、报关与场站放行的截止时间', '晚了 → 甩柜，等下一班船'],
        ['<b>预计开船</b>', '<span class="en">ETD</span>', '预计离港日', '改来改去 → 与信用证装运期冲突'],
        ['<b>预计到港</b>', '<span class="en">ETA</span>', '预计抵港日', '客户按 ETA 安排清关与销售'],
    ]))
    secs.append(h2('booking', '02', '订舱信：五样信息一次说清') + steps([
        ('货物', '品名 + HS code、件数、毛重、体积、是否危险品/电池；<span class="en">1,000 pcs LED panels, HS 9405.40, 50 cartons, 480 kg, 1.9 cbm, non-dangerous</span>。'),
        ('柜型与路线', '<span class="en">1 × 40HQ, Ningbo → Hamburg, ETD around 20 May</span>。'),
        ('条款', '贸易术语 + 谁付运费 + 是否指定货代：<span class="en">FOB Ningbo; freight collect; nominated forwarder is Nexus Logistics</span>。'),
        ('要求', '期望船期、到港时间、是否需要电放，写清并要 <span class="en">booking confirmation / S/O</span>。'),
        ('问题', '要截止时间：<span class="en">Please confirm the SI cutoff, VGM cutoff and port closing time for this vessel.</span>'),
    ]) + mail(
        [('Subject', 'Booking request — 1 × 40HQ, Ningbo to Hamburg, 1,000 pcs LED panels'), ('When', '预计船期前 2–3 周')],
        ['Dear Nexus Logistics team,',
         'We would like to book one 40HQ container from Ningbo to Hamburg for our order PI-2026-0418:',
         'Commodity: LED panel 36W, model BL-P36-40K, HS 9405.40<br />Quantity: 1,000 pcs, 50 cartons, gross weight 480 kg, 1.9 cbm, non-dangerous<br />Trade term: FOB Ningbo, Incoterms® 2020; freight collect; nominated forwarder: Nexus Logistics<br />Preferred vessel: ETD Ningbo around 20 May 2026, ETA Hamburg around 18 June',
         'Please send the booking confirmation / S/O and confirm the SI cutoff, VGM cutoff and port closing time for this vessel.',
         'Best regards,<br />Lin Tao · Brightline Lighting'],
        '订舱信不是「请帮我订舱」。品名、HS、件重体、柜型、路线、条款和一个具体问题——一次给全，货代才会回得快。'))
    secs.append(h2('delay', '03', '甩柜与延误：第一时间要三件事') + table(['要什么', '为什么', '英文'], [
        ['<b>书面原因</b>', '区分船公司超舱/政治/天气/你的责任；后面算费用靠它', '<span class="en">Could you confirm in writing the reason for the rollover?</span>'],
        ['<b>新船期与新单号</b>', 'ETA 要更新给客户与银行；信用证装运期是否受影响', '<span class="en">Please confirm the new vessel, ETD and ETA, and the new booking number.</span>'],
        ['<b>费用归属</b>', '先写清谁承担滞箱费、堆存费、改配费', '<span class="en">Please confirm whether the rollover affects our cost and whether any charges will be billed to us.</span>'],
    ]) + mail(
        [('Subject', 'Shipment delay notice — PI-2026-0418 · MV Ninghai 042E rolled to 27 May'), ('Tell', '客户 & 银行（若装运期受影响）')],
        ['Hi Anna,',
         'I have to update you on the shipment for PI-2026-0418: the carrier has rolled our container from the MV Ninghai 042E (ETD 20 May) to the next sailing on 27 May because of overbooking. The new ETA Hamburg is around 25 June.',
         'We have asked the carrier for a written rollover notice and confirmed that the additional storage and detention charges will not be billed to us. For the L/C, the latest shipment date is 31 May, so the 27 May sailing is still within the credit.',
         'I will send you the new B/L once issued and keep you posted every step. Sorry for the change, and thank you for your understanding.',
         'Best regards,<br />Lin Tao · Brightline Lighting'],
        '延误通知写四样：发生了什么、为什么、新船期与新 ETA、对合同与信用证的影响。别只说「货晚了，敬请谅解」。'))
    secs.append(h2('fees', '04', '滞箱费与附加费：先要明细，再谈归属') + table(['费用', '英文', '谁造成谁付', '怎么说'], [
        ['<b>滞箱费</b>', '<span class="en">detention</span>', '收货人用箱超期；若因船公司甩柜导致，不应由发货人付', '<span class="en">Could you send the breakdown and confirm the chargeable days against the container release date?</span>'],
        ['<b>滞港费</b>', '<span class="en">demurrage</span>', '货在港区超期未提；目的港由收货人负责', '<span class="en">The demurrage at destination should be for the consignee\'s account.</span>'],
        ['<b>改单费</b>', '<span class="en">amendment fee</span>', '谁要求改、谁写错，谁付', '<span class="en">Please confirm the amendment fee before proceeding.</span>'],
        ['<b>旺季附加费</b>', '<span class="en">PSS / peak season surcharge</span>', '按报价与合同约定', '<span class="en">Is this surcharge already included in our quoted rate?</span>'],
    ]))
    secs.append(errs('errors', '05', '中式纠错：订舱与延误', [
        [b('Please book the ship for us as soon as possible, thanks.'), g('Please book 1 × 40HQ, Ningbo to Hamburg, ETD around 20 May, 1,000 pcs LED panels, 480 kg, 1.9 cbm, FOB freight collect. Please confirm the SI cutoff and closing time.'), '订舱信要给柜型、路线、货物、条款和一个问题'],
        [b('The goods will arrive late, sorry.'), g('Our container was rolled from MV Ninghai 042E (ETD 20 May) to the next sailing on 27 May; the new ETA Hamburg is around 25 June. We have requested a written rollover notice and confirmed that detention will not be charged to us.'), '延误通知给原因、新日期与责任归属，不写空道歉'],
    ]))
    secs.append(h2('tip', '06', '与货代沟通的四句确认') + callout('tip', '写在便签上的四句', '<span class="en">Please confirm the booking.</span> / <span class="en">What is the SI cutoff and port closing time?</span> / <span class="en">Please confirm the reason for the rollover in writing.</span> / <span class="en">Could you send the breakdown before charging?</span>'))
    T.module_page(CFG, 'booking', title='订舱与延误：截关、甩柜、滞箱费英语 · 外贸英语学习站',
        desc='外贸订舱与延误沟通：截单/截关/ETD/ETA、订舱信范文、甩柜要三件事（书面原因、新船期、费用归属）、延误通知邮件、滞箱费与附加费说法。',
        eyebrow='模块 03 · 单证与物流', h1='订舱与延误', toc=toc, secs=secs,
        lead='货代这条线上，英语只有一个标准：<strong>时间点与责任清楚</strong>。截单、截关、ETD、ETA 每个都带日期写；被甩柜时，第一时间要到书面原因、新船期和费用归属——这三样比任何道歉都实用。',
        prev=('/docs/lc', '信用证审证'), next_=('/docs/compliance', '商检与认证'))


# =====================================================================  M4 商检与认证
def build_compliance():
    toc = [('certs', '六证速查'), ('answer', '怎么答「有没有证」'), ('process', '送检流程'), ('label', '标签与说明书'), ('errors', '中式纠错'), ('pack', '合规包 5 样')]
    secs = []
    secs.append(h2('certs', '01', '六证速查：管什么、哪个市场、客户最常问') + table(['认证 / 标志', '管什么', '主要市场', '客户最常问'], [
        ['<b>CE</b>', '欧盟合规标志（灯具通常涉及 LVD、EMC、RoHS、ErP 等指令/法规）', '欧盟 / 欧洲经济区', '<span class="en">Do you have CE for this model?</span>'],
        ['<b>UKCA</b>', '英国脱欧后的英国合格标志', '英国（英格兰、威尔士、苏格兰）', '<span class="en">Will UKCA replace CE on your labels?</span>'],
        ['<b>UL / ETL</b>', '北美安全认证（市场与客户要求，通常不是清关法定要求）', '美国 / 加拿大', '<span class="en">Is it UL listed?</span>'],
        ['<b>RoHS</b>', '限制有害物质（铅、汞、镉等）', '欧盟等', '<span class="en">Do you have a RoHS report?</span>'],
        ['<b>REACH</b>', '化学品注册、评估与限制（SVHC 清单）', '欧盟', '<span class="en">Can you confirm REACH compliance?</span>'],
        ['<b>FCC</b>', '美国电磁兼容（无线/数字设备）', '美国', '<span class="en">Does this need FCC?</span>'],
    ]) + callout('tip', '答认证的三个原则', '① 不造假：没有就说没有；② 说清三种状态：<strong>已有 / 自我声明可做 / 在办或需送检</strong>；③ 给时间与条件（样品、费用、几周）。'))
    secs.append(h2('answer', '02', '「有没有证」三种答法，各有句式') + table(['情况', '怎么回（例句）'], [
        ['<b>已有证书 / 报告</b>', '<span class="en">Yes — this model is CE marked and we have the DoC, LVD/EMC test reports and RoHS report on file. I can send the full package as a PDF today.</span>'],
        ['<b>可做 / 在办</b>', '<span class="en">This model is CE compliant and the DoC is on file; the UL testing is in progress with the lab and the report is expected around 15 June. Would that fit your launch timeline?</span>'],
        ['<b>做不了 / 不适用</b>', '<span class="en">This model is designed for 220–240V, so it is not suitable for the US market. For North America we can offer our BL-P36-US version, which is UL listed.</span>'],
        ['<b>客户要「我们的检测报告」</b>', '<span class="en">We can share the full test reports under NDA. May I send the NDA for signature first?</span>'],
    ]) + callout('warn', '别说这两句', b('We can provide any certificate you need.') + ' / ' + b('CE is easy, we can print the logo.') + '——证书造假一旦被查、被抽检，货会被扣、客户会被罚，责任回到你身上。'))
    secs.append(h2('process', '03', '送检流程与时间：提前讲，不被动') + steps([
        ('确认标准与型号', '同一系列可按主检型号覆盖；确认是整机、电源还是元器件；确认插头、电压、输入参数。'),
        ('询价与排期', '给实验室：产品规格书、电路/结构资料、目标标准与市场。问清费用、周期、样品数与整改次数。'),
        ('送样与测试', '常见周期 2–6 周（视项目与实验室排期）；测试失败可能需整改再测。'),
        ('报告与维护', '拿证后维护：标签、DoC、技术文件保存年限；换供应商/换关键件时评估是否需要重测。'),
    ]) + table(['客户问', '可以这样答'], [
        ['<span class="en">How long for UL?</span>', '<span class="en">Typically four to six weeks after the lab receives the samples, if no re-test is needed. We can book the slot now and share the test plan.</span>'],
        ['<span class="en">Who pays for the test?</span>', '<span class="en">The testing cost is USD 1,200 for this model; we can share it 50/50 on a confirmed order, or cover it ourselves and add it to the unit price for a trial order.</span>'],
        ['<span class="en">Can you send the certificate?</span>', '<span class="en">Yes — once you confirm the order, we will send the certificate, DoC and test reports together with the PI.</span>'],
    ]))
    secs.append(h2('label', '04', '标签与说明书：客户问得最多的小事') + table(['项目', '常见要求', '英文说法'], [
        ['<b>铭牌 / 标签</b>', '型号、额定电压频率、功率、防护等级、产地、批次', '<span class="en">The label shows model, 220–240V~ 50/60Hz, 36W, IP20, batch code and Made in China.</span>'],
        ['<b>能效标</b>', '欧盟能效等级、功率；美国 FTC 标签', '<span class="en">The product label follows EU ErP requirements; the energy class is E.</span>'],
        ['<b>说明书语言</b>', '目的国官方语言（英/法/德/西等）', '<span class="en">We can supply the manual in English, French and German; could you confirm which languages are required?</span>'],
        ['<b>包装标识</b>', '箱唛、警示语、回收标志、条码', '<span class="en">Please confirm the shipping marks and barcode format so we can print them before packing.</span>'],
    ]))
    secs.append(errs('errors', '05', '中式纠错：认证', [
        [b('All our products have UL, CE, RoHS and everything.'), g('This model is CE marked with the DoC, LVD/EMC and RoHS reports on file. The UL version BL-P36-US is listed; the report number is E123456.'), '不写「什么都有」；说清具体型号、状态与文号'],
        [b('You can use our CE certificate for any model.'), g('The CE coverage applies to models BL-P36 series; for the 40W version we would need an additional assessment, which takes about two weeks.'), '证书覆盖范围有限，言明边界比含糊承诺可信'],
    ]))
    secs.append(h2('pack', '06', '合规包里常备 5 样') + callout('tip', 'PDF 文件夹', '① 符合性声明 DoC / 证书；② 测试报告（LVD、EMC、RoHS 等）；③ 标签与铭牌样张；④ 说明书语言版；⑤ 型号覆盖清单。客户问起时一套发过去，比反复补件快一周。'))
    T.module_page(CFG, 'compliance', title='商检与认证：CE、UKCA、UL、RoHS、REACH、FCC 怎么答 · 外贸英语学习站',
        desc='外贸认证答复英语：CE、UKCA、UL/ETL、RoHS、REACH、FCC 六证速查；客户问「有没有证」的三种答法与例句；送检流程与周期；标签、能效标与说明书沟通；合规包 5 样。',
        eyebrow='模块 04 · 单证与物流', h1='商检与认证', toc=toc, secs=secs,
        lead='客户问「有没有 CE / UL」时，买的不是一张图，而是<strong>你敢不敢为它负责</strong>。这一页把六个最常见标志说清：管什么、哪个市场；再给你三种回答模板——已有、在办、不适用——以及送检、标签和那套该常备的合规文件。',
        prev=('/docs/booking', '订舱与延误'), next_=('/docs/claims', '短装破损与理赔'))


# =====================================================================  M5 理赔
def build_claims():
    toc = [('evidence', '证据链'), ('shortage', '短装怎么算'), ('damage', '破损与保险索赔'), ('carrier', '向承运人索赔'), ('errors', '中式纠错'), ('letter', '索赔信 4 要素')]
    secs = []
    secs.append(h2('evidence', '01', '证据链：到货当场就要做的四件事') + steps([
        ('卸货前', '拍柜门、封条号、柜号照片与视频；核对封条号与提单是否一致。'),
        ('卸货中', '按箱点数、拍照（外箱、内箱、产品标签、缺陷特写）；有破损先保留原状，不急着丢。'),
        ('签收单', '有破损或短少，在签收单上写备注：<span class="en">Received with 3 cartons damaged and 2 missing — subject to further claim.</span> 未备注的「clean POD」事后很难举证。'),
        ('通知', '书面并限时：按承运条款，明显货损应在交货时或发现后立即书面提出，隐蔽货损在发现后按合同/运单时限提出；同时通知货代与保险公司。'),
    ]) + callout('warn', '最贵的两个字', '签收时的「<span class="en">OK</span>」——签了清洁签收（clean receipt），再坏再少也很难向承运人主张。宁可加一句 <span class="en">subject to inspection</span>。'))
    secs.append(h2('shortage', '02', '短装：先对数，再谈怎么补') + table(['核对项', '对照什么', '常见原因'], [
        ['<b>总箱数</b>', 'PL 箱数 vs 实际收货箱数', '仓库少装、换箱漏记'],
        ['<b>每箱数量</b>', '内盒数量 × 箱数', '错装规格、内盒少装'],
        ['<b>封条号</b>', '提单/场站封条号 vs 实际封条', '途中开箱（需查柜）'],
        ['<b>SKU 混装</b>', '箱唛与 SKU 是否对应', '换标错贴、分拣错误'],
    ]) + mail(
        [('Subject', 'Short shipment claim — PI-2026-0418 · 40 pcs missing'), ('Attach', '签收备注、外箱标签、开箱视频、PL 对照')],
        ['Hi Anna,',
         'We have checked the packing record against your signed receipt and photos: 40 pcs of the 36W panel, model BL-P36-40K, are missing from cartons 47–48 of lot 3 (received 3 cartons short of the 50 listed on the packing list).',
         'We confirm the shortage is on our side. Two options for you: (1) we ship the 40 pcs free of charge with your next order, or (2) a credit note for 40 pcs at the invoice value. Please let us know which you prefer.',
         'We are sorry for the packing error and have added a double-count check to this lot.'],
        '短装信按「核对了什么 → 差多少 → 两个方案」写；不先追究谁的责任。'))
    secs.append(h2('damage', '03', '破损与保险索赔：两条线可以同时走') + table(['向谁', '依据', '要准备的单据', '时限'], [
        ['<b>承运人 / 货代</b>', '运输合同、提单条款', '签收备注、照片、封条号、POD、货损鉴定', '交货时或发现后立即/按运单规定时限书面通知'],
        ['<b>保险公司</b>', '保险单（CIF / CIP 下的卖方投保，或买方自保）', '保险单正本、发票、装箱单、提单、照片、修单/报废单、索赔函', '按保单规定（常见 30 天 / 2 年内）'],
        ['<b>卖方 / 工厂包装责任</b>', '合同包装条款', '装箱记录、检验报告、照片', '按合同索赔期'],
    ]) + mail(
        [('Subject', 'Insurance claim notice — B/L BL-2026-0418 · 12 pcs damaged in transit'), ('Attach', '保险单、CI、PL、B/L、POD 备注、照片 10 张、损坏估价单')],
        ['Dear Claims Department,',
         'We are writing to notify a claim under our Open Cover policy for 12 pcs of LED panel 36W, model BL-P36-40K, shipped under B/L BL-2026-0418, vessel MV Ninghai 042E, from Ningbo to Hamburg.',
         'The container seal was intact on arrival; 3 cartons were crushed at the corner and 12 pcs were cracked. Please find attached the insurance policy, commercial invoice, packing list, B/L, POD with the remark, 10 photos and a repair estimate of EUR 180.',
         'We would be grateful if you could confirm the claim reference and let us know whether a surveyor will be appointed.',
         'Yours faithfully,<br />Lin Tao · Brightline Lighting'],
        '保险索赔先「通知」再「核损」：邮件写明保单信息、损失数量与金额、附件清单，请对方给理赔编号。'))
    secs.append(h2('carrier', '04', '向承运人索赔：先保留权利，再谈金额') + table(['动作', '怎么说'], [
        ['<b>当场备注</b>', '<span class="en">Received with damage to 3 cartons and water staining on 2 cartons — subject to inspection.</span>'],
        ['<b>书面通知</b>', '<span class="en">We reserve our rights to claim for the cargo damage and will submit the quantum once the survey is completed.</span>'],
        ['<b>要单据</b>', '<span class="en">Could you send us the seal record, gate-out photos and the delivery receipt for the container?</span>'],
        ['<b>催进度</b>', '<span class="en">Could you confirm the claim reference and the next step, and whether the carrier has appointed a surveyor?</span>'],
    ]))
    secs.append(errs('errors', '05', '中式纠错：理赔', [
        [b('The goods are broken, please compensate immediately.'), g('We received 3 cartons damaged and 12 pcs cracked. The POD carries the remark "subject to inspection" and we have photos of the seal and cartons. Please confirm the claim reference and the next step.'), '先事实与证据，再谈补偿；索赔信不写情绪'],
        [b('Your packing is too bad. This is your fault.'), g('The cartons were crushed at the corner in transit; the seal was intact. We are claiming under the transport policy and will share the survey report with you once available.'), '破损先确认真实原因（运输/包装）；先保留权利再追责'],
    ]))
    secs.append(h2('letter', '06', '索赔信 4 要素') + callout('tip', '每封索赔信都有这四件事', '① 单号与货物（B/L、PI、型号、数量）；② 损失事实（数量、金额、照片/备注编号）；③ 损失原因与责任方（运输 / 包装 / 短装）；④ 诉求与附件清单（补货、折价、修单或退款）+ 下次时间点。'))
    T.module_page(CFG, 'claims', title='短装、破损与理赔：证据链与索赔函 · 外贸英语学习站',
        desc='外贸短装破损理赔英语：到货证据链四步与签收备注、短装核对与沟通信、破损保险索赔函范文、向承运人索赔与保留权利的说法。',
        eyebrow='模块 05 · 单证与物流', h1='短装、破损与理赔', toc=toc, secs=secs,
        lead='到货出了问题，真正决定赔不赔的是<strong>证据链</strong>：柜门封条照、签收备注、开箱视频、书面通知时间。这个模块把短装、破损、保险索赔与承运人索赔分三条线讲清，每一条都配一封可以直接改的信。',
        prev=('/docs/compliance', '商检与认证'), next_=('/docs/templates', '8 份模板库'))


# =====================================================================  模板
def build_templates():
    vars_ = [
        ('Customer', '客户称呼', 'Anna'),
        ('MyName', '你的名字', 'Lin Tao'),
        ('Company', '你的公司', 'Brightline Lighting'),
        ('Product', '产品', '36W LED panel'),
        ('Qty', '数量', '1,000 pcs'),
        ('PINo', 'PI 编号', 'PI-2026-0418'),
        ('InvoiceNo', '发票号', 'BL-2026-0418'),
        ('BLNo', '提单号', 'BL-2026-0418'),
        ('Vessel', '船名航次', 'MV Ninghai 042E'),
        ('Port', '港口', 'Hamburg'),
        ('ETD', '预计开船日', '20 May 2026'),
        ('NewDate', '新日期', '27 May 2026'),
        ('ClaimQty', '问题数量', '40 pcs'),
        ('CertName', '认证名称', 'CE / RoHS'),
    ]
    tpls = [
        ('01 寄单信 Cover Letter', '船开后当天',
         '逐项列清单 + 请签收确认', '中性',
         """Subject: Documents for {{PINo}} · Invoice No. {{InvoiceNo}} · {{Qty}} {{Product}}

Dear {{Customer}},

Please find enclosed the shipping documents for {{PINo}}, {{Qty}} of {{Product}}, invoice no. {{InvoiceNo}}:

1. Commercial Invoice (3 originals)
2. Packing List (3 originals)
3. Bill of Lading (3 originals, 3 copies) — vessel {{Vessel}}, ETD {{ETD}}, destination {{Port}}
4. Certificate of Origin (1 original)
5. Insurance Policy (1 original)

Please confirm receipt by return email, and let us know at once if anything is missing or needs correction.

Best regards,
{{MyName}} · {{Company}}""",
         '每份单据、份数、船名航次写全；最后一句是「请签收确认」，不是「请查收」。'),
        ('02 提单改单请求', '开船后 1 天内',
         '列明要改的栏、原文与改后', '中性',
         """Subject: B/L draft amendment — {{BLNo}}

Dear Nexus Logistics team,

Thanks for the B/L draft ({{BLNo}}). Please amend the following before issuing the final original:

1. Consignee: change to "{{Customer}}" exactly as shown on the invoice.
2. Description: change to "{{Product}}", as per the commercial invoice.
3. Port of discharge: {{Port}}.
4. On board date: {{ETD}}.

Could you confirm the corrected draft and the expected issue date by 12:00 today?

Best regards,
{{MyName}} · {{Company}}""",
         '改单请求三件套：哪一栏、原文、改后；加「何时确认」。拖到交单日前才改，就要付改单费还可能赶不上。'),
        ('03 改证请求', '收到证 2 个工作日内',
         '条款号 + 改什么 + 改成什么', '中性',
         """Subject: L/C amendment request — L/C No. {{PINo}}

Dear {{Customer}},

Thank you for arranging the L/C for {{PINo}}, {{Qty}} of {{Product}}. We have reviewed the credit and would ask for the following amendments:

1. Latest shipment date: extend from the current date to {{NewDate}}.
2. Inspection certificate: to be issued by an independent inspection company, not by the applicant.
3. Expiry place: available for negotiation in China.

Besides the above, all terms remain unchanged. Could you confirm once the amendment is issued?

Best regards,
{{MyName}} · {{Company}}""",
         '引用条款号；一次改完所有项，避免一轮又一轮改证。'),
        ('04 订舱信 Booking Request', '船期前 2–3 周',
         '货描 + 柜型路线 + 条款 + 一个具体问题', '中性',
         """Subject: Booking request — 1 x 40HQ, {{Port}} bound, {{Qty}} {{Product}}

Dear Nexus Logistics team,

We would like to book one 40HQ container for our order {{PINo}}:

Commodity: {{Product}} (HS 9405.40, 50 cartons, 480 kg, 1.9 cbm, non-dangerous)
Trade term: FOB Ningbo, Incoterms(R) 2020; freight collect
Preferred vessel: ETD around {{ETD}}, destination {{Port}}

Please send the booking confirmation / S/O and confirm the SI cutoff, VGM cutoff and port closing time for this vessel.

Best regards,
{{MyName}} · {{Company}}""",
         '把货描、件重体写全；最后一个问题是「截单/截关时间」，它决定你能不能赶上船。'),
        ('05 甩柜与延误通知', '确认当天',
         '原因 + 新船期 + 对合同/证影响', '中性',
         """Subject: Shipment delay notice — {{PINo}} · {{Vessel}} rolled to {{NewDate}}

Hi {{Customer}},

I have to update you on {{PINo}} ({{Qty}} of {{Product}}): the carrier has rolled our container from {{Vessel}} to the next sailing on {{NewDate}} because of overbooking. The new ETA {{Port}} is around the same time plus one week.

We have asked the carrier for a written rollover notice and confirmed that additional storage and detention charges will not be billed to us. We will send the new B/L as soon as it is issued and update you every Monday until the goods are on board.

Best regards,
{{MyName}} · {{Company}}""",
         '延误通知四样：什么、为什么、新日期、影响。客户最关心的是新日期是否还赶得上他的销售。'),
        ('06 认证答复', '客户问「有证吗」',
         '已有 / 在办 / 不适用 + 下一步', '中性',
         """Subject: Re: {{CertName}} for {{Product}} — status and documents

Hi {{Customer}},

Thanks for your question about {{CertName}} for {{Qty}} of {{Product}}.

Status: this model is covered by {{CertName}}. We hold the DoC and test reports on file and can send the full PDF package today.
(If in progress: the testing is with the lab and the report is expected on {{NewDate}}. Would that fit your launch timeline?)
(If not applicable: this model is for 220-240V and is not suitable for the US market; we can offer the US version which is UL listed.)

Once you confirm the order, we will send the certificate, DoC and test reports together with the PI.

Best regards,
{{MyName}} · {{Company}}""",
         '三种状态各写一句，按实际情况留一条；不写「everything is available」。'),
        ('07 短装回复与补货', '核对完当天',
         '核对结果 + 差额 + 两个方案', '中性',
         """Subject: Short shipment claim — {{PINo}} · {{ClaimQty}} missing

Hi {{Customer}},

We have checked the packing record against your signed receipt and photos: {{ClaimQty}} of the {{Qty}} {{Product}} (invoice {{InvoiceNo}}) are missing from the last lot.

We confirm the shortage is on our side. Two options for you:
(1) we ship {{ClaimQty}} free of charge with your next order, or
(2) a credit note for {{ClaimQty}} at the invoice value.

Please let us know which you prefer. We have added a double-count check before sealing.

Best regards,
{{MyName}} · {{Company}}""",
         '确认事实、给两个方案、说改进；不要先问「你们怎么数的」。'),
        ('08 破损保险索赔函', '发现后 48 小时内',
         '保单与提单信息 + 损失 + 附件清单', '中性',
         """Subject: Insurance claim notice — B/L {{BLNo}} · {{ClaimQty}} damaged in transit

Dear Claims Department,

We are writing to notify a claim for {{ClaimQty}} of {{Product}}, shipped under B/L {{BLNo}}, vessel {{Vessel}}, ETD {{ETD}}, from China to {{Port}}.

The container seal was intact on arrival; cartons were crushed and {{ClaimQty}} were damaged. Attached: insurance policy, commercial invoice, packing list, B/L, POD with the remark, photos and a repair estimate.

Could you confirm the claim reference and advise whether a surveyor will be appointed? We will submit the final quantum once the survey report is available on {{NewDate}}.

Yours faithfully,
{{MyName}} · {{Company}}""",
         '先「通知」后「核损」：写保单/提单/船名、数量、附件清单、要理赔编号。不附照片就发信，理赔会被退回来。'),
    ]
    T.templates_page(CFG, 'templates',
        title='单证与物流模板库 · 外贸英语学习站',
        desc='8 份单证与物流模板：寄单信、提单改单、改证请求、订舱信、甩柜延误通知、认证答复、短装回复、破损保险索赔函；14 个变量一次填写。',
        eyebrow='单证物流模板库 · 8 份',
        h1='8 份，<br />从寄单信到保险索赔',
        lead='寄单信、提单改单、改证请求、订舱信、甩柜通知、认证答复、短装回复、保险索赔。上面一排填一次，下面 8 份里的占位符会同时替换——空格和大小写按你要的来，没填的 <span class="var-hl" style="color:var(--color-brand-light);font-weight:700">{{占位符}}</span> 会高亮，提醒你别把占位符发出去。',
        note='填空内容只存在你本机浏览器（localStorage），不会上传，也不会和邮件、展会、电话会议、开发跟进、合同条款五个模板库串值。换设备或清缓存后需重填。',
        toolbar_key='docs-tpl-vars', vars_=vars_, tpls=tpls,
        prev=('/docs/claims', '短装破损理赔'), next_=('/docs/phrases', '60 条句式库'))


# =====================================================================  句式
def build_phrases():
    groups = [
        ('paperwork', '单证与寄单 · Documents', [
            ('Please find enclosed the shipping documents for PI-2026-0418.', '随函附上 PI-2026-0418 的装运单据。', '偏正式'),
            ('Enclosed are three originals and three copies of the bill of lading.', '随函附上提单三正三副。', '偏正式'),
            ('Please confirm receipt by return email.', '请回复确认收到。', '中性'),
            ('Could you confirm that all five documents are enclosed and correct?', '请确认五份单据齐全且无误。', '中性'),
            ('Please amend the B/L consignee to match the commercial invoice.', '请将提单收货人改为与商业发票一致。', '中性'),
            ('The description should read "LED panel 36W, model BL-P36-40K".', '品名应为“LED panel 36W, model BL-P36-40K”。', '中性'),
            ('The B/L date must be the on board date.', '提单日期须为装船日期。', '偏正式'),
            ('Let me check the packing list against the bill of lading.', '我来核对装箱单与提单。', '中性'),
            ('The gross weight on the packing list does not match the B/L.', '装箱单上的毛重与提单不一致。', '中性'),
            ('Please send the corrected draft by 12:00 today.', '请于今天 12 点前发更正后的提单草稿。', '中性'),
            ('The invoice value is USD 12,400.00, FOB Ningbo, Incoterms® 2020.', '发票金额为 12,400.00 美元，FOB 宁波，Incoterms® 2020。', '偏正式'),
            ('We will courier the originals today and send you the tracking number.', '我们今天快递正本并发送快递单号。', '中性'),
        ]),
        ('lc', '信用证与审证 · Letter of Credit', [
            ('We have reviewed L/C No. LC-2026-0418 and request the following amendments.', '我们已审阅 LC-2026-0418，请做以下修改。', '偏正式'),
            ('Please extend the latest shipment date to 31 May 2026.', '请将最迟装运期延至 2026 年 5 月 31 日。', '中性'),
            ('Please make the credit available for negotiation in China.', '请将信用证交单地设在中国议付。', '中性'),
            ('The inspection certificate should be issued by an independent inspection company.', '检验证书应由独立检验机构出具。', '中性'),
            ('We cannot accept a certificate signed by the applicant.', '我们不能接受由开证申请人签署的证书。', '直接'),
            ('The credit should be irrevocable and available at sight.', '信用证应为不可撤销即期。', '偏正式'),
            ('Please add a tolerance of plus or minus 5%.', '请增加 ±5% 的溢短装公差。', '中性'),
            ('We have received your notice of discrepancy dated 24 May.', '我们已收到贵行 5 月 24 日的拒付/不符点通知。', '偏正式'),
            ('We are arranging a corrected policy and will represent documents within the credit validity.', '我们正在安排更正保单，并将在信用证有效期内重新交单。', '中性'),
            ('Could you please advise whether the applicant would accept a waiver?', '请告知开证申请人是否接受不符点弃权？', '中性'),
            ('Please confirm once the amendment is issued.', '修改证开出后请确认。', '中性'),
            ('All other terms remain unchanged.', '其余条款不变。', '偏正式'),
        ]),
        ('booking', '订舱与延误 · Booking & Delays', [
            ('We would like to book one 40HQ from Ningbo to Hamburg.', '我们想订一个 40HQ，宁波到汉堡。', '中性'),
            ('The cargo is non-dangerous: 1,000 pcs, 50 cartons, 480 kg, 1.9 cbm.', '货物非危险品：1,000 件、50 箱、480 千克、1.9 方。', '中性'),
            ('Could you confirm the SI cutoff, VGM cutoff and port closing time?', '请确认截单、VGM 截止与截关时间？', '中性'),
            ('Please send the booking confirmation or S/O.', '请发送订舱确认或 S/O。', '中性'),
            ('The carrier has rolled our container to the next sailing.', '船公司将我们的柜子甩到了下一班船。', '中性'),
            ('Could you confirm in writing the reason for the rollover?', '请书面确认甩柜原因？', '中性'),
            ('Please confirm the new vessel, ETD and ETA.', '请确认新船名、开船与到港时间。', '中性'),
            ('Will any detention or storage charges be billed to us?', '滞箱费与堆存费会向我们收取吗？', '中性'),
            ('Could you send the breakdown before charging?', '收费前请先发明细？', '中性'),
            ('Is the peak season surcharge included in our quoted rate?', '旺季附加费是否已含在报价里？', '中性'),
            ('We need the corrected B/L before the SI cutoff.', '我们需要在截单前拿到更正后的提单。', '中性'),
            ('Please treat this as urgent — the vessel closes tomorrow at 12:00.', '请加急处理——明天 12 点截关。', '中性'),
        ]),
        ('compliance', '商检与认证 · Compliance', [
            ('This model is CE marked and the DoC is on file.', '该型号有 CE 标志，符合性声明已存档。', '中性'),
            ('We hold the LVD, EMC and RoHS test reports for this series.', '我们保存了该系列的 LVD、EMC 与 RoHS 测试报告。', '中性'),
            ('The UL testing is in progress and the report is expected in June.', 'UL 测试进行中，报告预计 6 月出。', '中性'),
            ('This model is for 220–240V and is not suitable for the US market.', '该型号为 220–240V，不适用于美国市场。', '中性'),
            ('We can offer the US version, which is UL listed.', '我们可以提供有 UL 认证的美版。', '中性'),
            ('We can share the full test reports under NDA.', '我们可在签署保密协议后提供完整测试报告。', '中性'),
            ('Could you confirm which standards are required for your market?', '请确认贵市场要求哪些标准？', '中性'),
            ('The label shows model, voltage, wattage, IP rating and batch code.', '标签上有型号、电压、功率、防护等级与批次号。', '中性'),
            ('We can supply the manual in English, French and German.', '说明书可提供英文、法文与德文本。', '中性'),
            ('Please confirm the shipping marks and barcode format before packing.', '包装前请确认箱唛与条码格式。', '中性'),
            ('The certificate is valid for the models listed in the annex.', '证书对附件所列型号有效。', '偏正式'),
            ('We cannot issue a certificate for a model we have not tested.', '未测试的型号我们不能出证。', '直接'),
        ]),
        ('claims', '短装破损理赔 · Shortage & Claims', [
            ('We received the container with the seal intact.', '我们收货时柜封完好。', '中性'),
            ('The POD carries the remark "3 cartons damaged — subject to inspection".', '签收单注明「3 箱破损——待检验」。', '偏正式'),
            ('We are writing to notify a claim under our policy.', '我们致函就保单提出索赔通知。', '偏正式'),
            ('40 pcs are missing from cartons 47–48 of lot 3.', '第 3 批第 47–48 箱少 40 件。', '中性'),
            ('We confirm the shortage is on our side.', '我们确认短少是我方原因。', '中性'),
            ('We can ship the missing 40 pcs free of charge with your next order.', '我们可在您下批单中免费补发少的 40 件。', '中性'),
            ('Alternatively, we can issue a credit note at the invoice value.', '或者，我们可按发票金额开具贷记单。', '中性'),
            ('Please let us know which option you prefer.', '请告知您倾向哪个方案。', '中性'),
            ('We reserve our rights to claim for the cargo damage.', '我们保留就货损索赔的权利。', '偏正式'),
            ('Could you send us the seal record and gate-out photos?', '请提供封条记录与出场照片？', '中性'),
            ('Could you confirm the claim reference and whether a surveyor will be appointed?', '请确认理赔编号以及是否指派检验人？', '中性'),
            ('Attached are the policy, invoice, packing list, B/L, POD and photos.', '随附保单、发票、装箱单、提单、签收单与照片。', '中性'),
        ]),
    ]
    n = sum(len(g[2]) for g in groups)
    assert n == 60, n
    T.phrases_page(CFG, 'phrases',
        title='单证与物流句式库 · 外贸英语学习站',
        desc='60 条单证与物流短句：单证与寄单、信用证与审证、订舱与延误、商检与认证、短装破损理赔五组，中英对照并标语气。',
        eyebrow='单证物流句式库 · 60 条',
        h1='60 条单证物流短句，按一票货的流程分类',
        lead='按一票货的流程分：记单与寄单 → 信用证审证 → 订舱与延误 → 商检认证 → 理赔。',
        placeholder='搜索英文或中文，例如：B/L、amendment、rollover、claim…',
        groups=groups, prefix='d',
        prev=('/docs/templates', '8 份模板库'), next_=('/docs/checklist', '10 项检查清单'))


# =====================================================================  清单
def build_checklist():
    toc = [('check', '10 项清单'), ('match', '单单一致速查'), ('pits', '五个单证物流坑')]
    groups = [
        ('装船前 · 4 项', [
            ('d1', '单证清单齐：PI、CI、PL、B/L、CO / Form E、保险单、检验证书，每种确认谁出、份数多少', '信用证下按证上的出证方与措辞，不按习惯'),
            ('d2', '单单一致：品名型号、数量、毛净重、金额、港口、装运日在 CI / PL / B/L / CO 对得上', '信用证品名照抄证上措辞，不同写法会被判不符'),
            ('d3', '信用证三筛子先看：金额与公差、最迟装运日、有效期与交单地', '软条款（申请人出证/会签）立刻提改证，收到证 2 天内'),
            ('d4', '订舱确认到手：S/O、截单、VGM、截关时间与 ETD；SI 按时提交', '订舱信带品名/HS/件重体/柜型/条款，拿回截止时间'),
        ]),
        ('交单与运输 · 3 项', [
            ('d5', '提单草稿核对：抬头、通知方、品名、港口、装船日；改单在装船后 1 天内提出', '正本 / 电放 / 海运单先定；电放前确认全款到账'),
            ('d6', '交单期前备齐：交单信列单证份数 + 发票号 + 船名航次 + 请签收确认', '交单期前 5 个工作日备单，逸期就改证或改单'),
            ('d7', '拿到底单与船期：B/L 号、ETD、ETA；船开后当天发 shipment notice 给客户', '客户、货代说清；延误别隐瞒，事实 + 新日期'),
        ]),
        ('到货与理赔 · 3 项', [
            ('d8', '甩柜/延误时三件事：书面原因、新船期与新 ETA、滞箱费与堆存费归属', '船司超舱导致的滞箱费不轻易认；要明细再付'),
            ('d9', '客户问认证先答三步：有没有、哪个型号、哪一种状态（已有/在办/不适用）', '不写「什么证都有」；按系列给文号与报告'),
            ('d10', '到货四步：卸货前拍柜门封条、签收单备注、留照片视频、48 小时内书面通知', '短装/破损两方案：补发或贷记单；保险索赔先通知再核损'),
        ]),
    ]
    after = [h2('match', '02', '单单一致速查：六个字段') + table(['字段', 'CI', 'PL', 'B/L', 'CO / 证'], [
        ['<b>品名 / 型号</b>', '完整描述', '同 CI', '同 CI，不写 see attached', '同 CI'],
        ['<b>数量</b>', '1,000 pcs', '1,000 pcs', '1,000 pcs', '1,000 pcs'],
        ['<b>毛净重</b>', '与 PL 一致', '毛 480 / 净 450 kg', '毛 480 kg', '—'],
        ['<b>金额 / 币种</b>', 'USD 12,400.00', '—', '—', '引用发票号'],
        ['<b>港口 / 路线</b>', 'Ningbo → Hamburg', '—', 'Ningbo → Hamburg', '—'],
        ['<b>日期</b>', '≤ 装运日', '同 CI', '装船日 = 装运日', '≤ 装运日'],
    ]),
        h2('pits', '03', '五个最容易出钱的坑') + steps([
            ('品名差一个词', '发票写 <span class="en">LED panel 36W</span>，提单写 <span class="en">LED lighting fixture</span>——银行判不符点、海关查验。信用证下照抄证上原文。'),
            ('保险单日期晚于装运日', '不合规也不符点；船期确认当天投保，日期 ≤ 装运日。'),
            ('交单期算错', '装运后 21 天交单，但你用「收到提单后」开始算——证上写的是装运日或提单日后。按证算。'),
            ('甩柜没要书面通知', '口头一句 <span class="en">rolled to next week</span>，第二天滞箱费账单来了。邮件要「书面原因 + 新船期 + 费用归属」。'),
            ('签收单签成 clean POD', '没有备注的签收单，事后破损短装很难向承运人主张。宁写 <span class="en">subject to inspection</span>。'),
        ])]
    T.checklist_page(CFG, 'checklist',
        title='单证与物流检查清单 · 外贸英语学习站',
        desc='单证与物流 10 项检查清单：装船前 4 项、交单与运输 3 项、到货与理赔 3 项；附单单一致六字段速查表与五个单证物流坑。勾选状态独立记在本机浏览器。',
        eyebrow='装船前 · 交单中 · 到货后',
        h1='单证与物流检查清单',
        toc=toc, key='docs-check', done_msg='可以发单了',
        lead='单证和物流的坑，几乎都出在<strong>一处对不上、一个时间点没写清、一份证据没留</strong>：发票与提单品名差一个词、保险单日期晚于装船日、甩柜只收到一句口头通知、签收单写了 clean POD。<br />这张清单分装船前、交单与运输、到货与理赔三段共 10 项，勾选状态只存在本机浏览器，与前面六份清单分开记。',
        intro_title='装船前 / 交单与运输 / 到货与理赔 10 项', groups=groups, after=after,
        prev=('/docs/phrases', '60 条句式库'), next_=('/docs/quiz', '8 题自测'))


# =====================================================================  自测
def build_quiz():
    qs = [
        ('单证 · 单单一致', '发票上品名是 <span class="en">LED panel 36W</span>，信用证描述是 <span class="en">LED PANEL, 36W, MODEL BL-P36-40K</span>。发票怎么打？',
         [('按自己习惯写 <span class="en">LED panel 36W</span>。', False),
          ('按信用证原文一字不差打，包括标点与型号。', True),
          ('写 <span class="en">see attached specification</span>。', False),
          ('写简单点，银行不会看那么细。', False)],
         '信用证下的单据必须和证上的货物描述<strong>严格一致</strong>；差一个词都可能是不符点。照抄证上原文，改字之前先改证。'),
        ('信用证 · 审证顺序', '拿到一份新信用证，你最先看哪三项？',
         [('包装、唛头、运费。', False),
          ('金额与公差、最迟装运期、有效期与交单地。', True),
          ('开证行地址、开证人名字、电话。', False),
          ('保险单条款、检验证书格式。', False)],
         '先看三个「筛子」：<strong>金额与公差、最迟装运期、有效期与交单地</strong>。这三个不对，其他单证做得再漂亮也可能收不到钱。'),
        ('信用证 · 软条款', '信用证要求 <span class="en">inspection certificate to be issued and signed by the applicant</span>。你应该？',
         [('照做，反正客户开了证。', False),
          ('在收到证后 2 个工作日内提出改证：改由独立检验机构出证。', True),
          ('自己出一份证书。', False),
          ('不管它，交了再说。', False)],
         '由申请人出证或会签是典型<strong>软条款</strong>，付款开关握在对方手里。收到证后立刻书面提改证，改成独立第三方出证。'),
        ('单证 · 提单', '客户说「这是我们老供应商，直接电放吧，钱下周付」。你怎么回？',
         [('好，马上电放。', False),
          ('No problem, will do it today.', False),
          ('可以先排产；电放要等全部货款到账并书面确认后办理。', True),
          ('DHL 寄正本也比较快，我给你寄过去。', False)],
         '电放 = 放货，款没到就放货，货权就丢了。正确说法：<span class="en">We will arrange the telex release once the balance is received and confirmed in writing.</span>'),
        ('订舱 · 甩柜', '货代打电话说：「你的柜子被甩了，等下一班。」你第一步要做什么？',
         [('口头接受，等下一班。', False),
          ('要书面甩柜通知、新船期与新 ETA，并确认滞箱/堆存费不会算到你头上。', True),
          ('马上自己订机票去港口。', False),
          ('先告诉客户「不好意思货晚了」，不解释原因。', False)],
         '甩柜要三件事：<strong>书面原因、新船期与新 ETA、费用归属</strong>。口头一句「等下一班」没凭据，后面费用与对客户的解释都难。'),
        ('认证 · 没有证书', '客户问 <span class="en">Do you have UL for this model?</span>，你只有 CE 和 RoHS。最合适的回复是？',
         [('Yes, we have all certificates.', False),
          ('UL? No problem, 可以印在标签上。', False),
          ('这个型号目前没有 UL；测试进行中，报告预计 6 月出。若市场要求 UL，我们可以提供美版 UL 型号。', True),
          ('客户不会查，贴个标就行。', False)],
         '认证答复三原则：<strong>不造假、说清状态（已有/在办/不适用）、给替代与时间</strong>。美国市场还适用电压不同，要顺带提 US version。'),
        ('理赔 · 证据链', '客户发来照片：外箱被压坏，里面 12 件面板碎了。签收单上没有备注。最先该做什么？',
         [('马上说「这不是我们的责任」。', False),
          ('先确认当天的卸货前照片、签收单原文、封条号与开箱视频，再决定走承运人还是保险。', True),
          ('给客户直接退 50 美元。', False),
          ('回复「可能是运输问题，你去找货代」。', False)],
         '签收单没有备注 = 清洁签收，向承运人索赔会变难。还要查柜门照片/封条照：若封条完好而外箱受压，多半是装箱/堆码或运输中的问题，再定走保险或补货。'),
        ('短装 · 方案', '你核对后确认：50 箱里少了 40 件，是自己装箱少了。给客户的信应该怎么写？',
         [('<span class="en">Please check your count again, our warehouse never makes mistakes.</span>', False),
          ('承认短少 + 两个方案（下批免费补发 40 件 / 按发票价开贷记单）+ 说改进。', True),
          ('只写 <span class="en">Sorry for the shortage.</span>', False),
          ('等客户提出索赔再回。', False)],
         '短装确认后 24 小时内给方案比认错更专业。固定句式：<span class="en">We confirm the shortage is on our side. Two options: (1) we ship the missing 40 pcs free with your next order, or (2) a credit note at the invoice value.</span>'),
    ]
    T.quiz_page(CFG, 'quiz',
        title='单证与物流情景自测 · 外贸英语学习站',
        desc='8 道单证与物流情景单选题：单单一致、审证顺序、L/C 软条款、电放与货权、甩柜三件事、没有 UL 怎么办、破损证据链、短装方案，选完立刻判定并给解析。',
        eyebrow='单证物流情景自测 · 8 题',
        h1='八个单证物流瞬间，看看你会怎么处理',
        lead='每题一个真实场景——品名对不上、证里带软条款、客户要电放、柜子被甩、没有 UL、货到破损、少装了货。选完立刻判定并给解析。错的题比对题有用：那就是下一票货会踩的坑。',
        questions=qs,
        msgs=('全对。单单一致、审证、订舱与理赔的关键动作，你已经能独立跟完一票货了。', '基本过关，把错题的说明再看一遍，尤其是审证顺序和证据链那两题。', '建议回到「单证清单」和「信用证审证」再过一轮，再回来做一次。'),
        prev=('/docs/checklist', '10 项检查清单'), next_=('/docs/', '← 主题首页'))


if __name__ == '__main__':
    build_home()
    build_paperwork()
    build_lc()
    build_booking()
    build_compliance()
    build_claims()
    build_templates()
    build_phrases()
    build_checklist()
    build_quiz()
    print('docs built: 10 pages')
