# -*- coding: utf-8 -*-
"""Topic 05 合同与条款（/contracts/）：12 页（首页 + 6 模块 + 术语 + 模板 + 句式 + 清单 + 自测）。
运行：python tools/build_contracts.py
"""
import topiclib as T
from topiclib import h2, p, en, table, steps, mail, callout, cards, pager

CFG = dict(
    key='contracts', dir='contracts', home='/contracts/',
    brand_sub='外贸英语 · 合同条款',
    nav=[
        ('/', '首页'), ('/contracts/', '合同条款'), ('/contracts/templates', '模板库'),
        ('/contracts/phrases', '句式库'), ('/contracts/terms', '术语速查'), ('/email/', '邮件英语'),
        ('/outreach/', '开发跟进'), ('/contracts/checklist', '检查清单'), ('/contracts/quiz', '自测'),
    ],
    foot_desc='外贸英语学习站。主题一《邮件英语》管写，主题二《展会与客户拜访》管面对面，主题三《电话与视频会议》管实时，主题四《客户开发与跟进》管第一封信，主题五《合同与条款》管成交后的白纸黑字：把报价到 PI、Incoterms 2020、付款方式、检验与索赔、交期违约与合同措辞拆成能直接对照的句型和条款写法。',
    foot_nav=[
        ('/', '首页'), ('/contracts/', '合同与条款'), ('/contracts/quote', '从报价到 PI'),
        ('/contracts/incoterms', 'Incoterms 2020'), ('/contracts/payment', '付款条款'),
        ('/contracts/inspection', '检验与索赔'), ('/contracts/delivery', '交期与违约'),
        ('/contracts/wording', '合同措辞'), ('/contracts/terms', '30 条术语'),
        ('/contracts/templates', '模板库'), ('/contracts/phrases', '句式库'),
        ('/contracts/checklist', '检查清单'), ('/contracts/quiz', '自测'), ('/email/', '邮件英语'),
        ('/outreach/', '开发跟进'), ('/calls/', '电话会议'), ('/glossary/', '行业词汇'),
        ('/contracts/#faq', '常见问题'),
    ],
    foot_notes=[
        '内容基础：合同与贸易术语参考《商务英语常用术语释义》《商务英语实战精选》《Guide to Good Business Communications》及 ICC Incoterms® 2020 公开说明。例句中的公司、金额、日期、港口与单号均为虚构，仅作写法演示；Incoterms 规则以国际商会（ICC）官方文本为准。',
        '免责提示：站内条款措辞与对照仅供学习与起草参考，不构成法律意见。正式合同应依据适用法与交易实际，由执业律师或合规人员审阅；援引 Incoterms 时必须写明「Incoterms® 2020」、术语与具体地点。',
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
        (None, 'Principle 01', '一个词写全：术语 + 地点 + 版本',
         '<span class="en">FOB Ningbo, Incoterms® 2020</span> 和 <span class="en">FOB</span> 是两回事：风险在哪一刻转移、运费谁付、保险谁买，全靠这三个信息。', None),
        (None, 'Principle 02', '动词决定义务',
         '<span class="en">shall</span> 是义务，<span class="en">may</span> 是权利，<span class="en">must</span> 是硬性要求。用错一个词，责任就从「必须做」变成「可以做」。', None),
        (None, 'Principle 03', '把争议写成流程',
         '检验、索赔、迟延、不可抗力——每一项都写成<strong>有起算点、有期限、有证据、有上限</strong>的流程，而不是「尽快」「合理」。', None),
    ], 3)

    five = steps([
        ('报价单 → PI', '报价单列清 12 个字段；PI 把价格、交期、付款、术语、有效期锁死，要求客户签回。'),
        ('选一个 Incoterms 并写全', '海运常用 FOB / CFR / CIF，门到门看 DAP / DDP；拼写「术语 + 地点 + Incoterms® 2020」。'),
        ('定付款方式与节点', 'T/T 定金 + 尾款见提单副本、L/C 即期不可撤销、D/P、O/A 账期——写清百分比与起算点。'),
        ('检验、索赔期、补救', '写明标准（AQL 或样品）、验货时点、索赔的日历天数与起算日，以及补货 / 折价 / 退货三选一。'),
        ('交期、违约、不可抗力', '交期起算写「收到定金且确认 PI 后」；迟延通知与违约金上限；不可抗力通知与证明。'),
    ])

    mods = cards([
        ('/contracts/quote', 'Module 01', '从报价到 PI', '报价单 12 字段、有效期与调价、PI 是什么、签回确认三件事。', '<span class="badge badge--live">12 分钟</span>'),
        ('/contracts/incoterms', 'Module 02', 'Incoterms 2020', 'EXW / FOB / CFR / CIF / DAP / DDP 六张速查卡、风险转移点、常见误用。', '<span class="badge badge--live">18 分钟</span>'),
        ('/contracts/payment', 'Module 03', '付款条款', 'T/T 比例与节点、L/C 要点与软条款、D/P 与 O/A 账期、四种方式对照。', '<span class="badge badge--live">15 分钟</span>'),
        ('/contracts/inspection', 'Module 04', '检验与索赔期', 'AQL 抽样、第三方验货、索赔期的起算与证据链、补货/折价/退货。', '<span class="badge badge--live">12 分钟</span>'),
        ('/contracts/delivery', 'Module 05', '交期、违约与不可抗力', '交期起算点、迟延通知、违约金上限、不可抗力条款与争议解决。', '<span class="badge badge--live">12 分钟</span>'),
        ('/contracts/wording', 'Module 06', '合同往来措辞', 'shall / must / may、模糊词黑名单、提异议改条款、书面确认与变更。', '<span class="badge badge--live">12 分钟</span>'),
    ], 3)

    incos = table(['术语', '风险转移点', '主运费', '保险', '常用'], [
        ['<b>EXW</b>', '在卖方场所交给买方处置时', '买方', '买方', '买方自提、样品'],
        ['<b>FOB</b>', '货物装上买方指定船舶时', '买方', '买方', '海运整柜/拼箱'],
        ['<b>CFR</b>', '装船时（同 FOB）', '卖方', '买方', '海运，卖方付运费'],
        ['<b>CIF</b>', '装船时（同 FOB）', '卖方', '卖方（最低险别）', '海运，卖方付运费+保险'],
        ['<b>DAP</b>', '运抵指定目的地、待卸货时', '卖方', '卖方', '空运/陆运/门到门'],
        ['<b>DDP</b>', '运抵指定目的地、已办进口清关', '卖方', '卖方', '卖方能办进口清关时'],
    ]) + callout('tip', '记住一句', 'FOB / CFR / CIF 的风险都在<strong>装船时</strong>转移，差别只在卖方付不付运费、买不买保险；DAP / DDP 的风险到<strong>目的地</strong>才转。')

    faq = cards([
        (None, 'FAQ', 'Incoterms 管什么、不管什么？',
         '只管交货、风险、费用与手续的分界；不管付款、所有权、验收标准、违约救济。付款和质保要另行写在合同里。', None),
        (None, 'FAQ', '报价单写了 FOB Ningbo，客户让改 DDP 怎么办？',
         '先说清 DDP 需要卖方承担进口清关与税费，通常无法在当地合规完成；给 DAP + 客户自清关的方案，或 DDP 但逐项列明税费与清关服务。', None),
        (None, 'FAQ', 'CIF 保费应该按多少买？',
         'Incoterms 2020 下卖方只需按合同价 110% 投保协会货物条款（ICC）最低险别（C 险）。需要一切险（A 险）要在合同里另行约定。', None),
        (None, 'FAQ', 'L/C 最容易出什么事？',
         '软条款（由开证申请人出具或会签检验证书等）、单据不符点、有效期与交单地在外。开证前逐条审，能改证就改证。', None),
        (None, 'FAQ', '索赔期写「30 天」还是「30 个工作日」？',
         '写日历天并写起算日：<span class="en">within 15 calendar days after arrival at the destination port</span>。不写起算点、写「尽快」，等于没有期限。', None),
        (None, 'FAQ', '合同写英文还是中英对照？',
         '外商常用英文；争议解决与适用法写清。中英对照时加一句「两种文本不一致时以英文为准」以避免歧义。', None),
    ], 2)

    main = """  <section class="hero">
    <div class="shell">
      <p class="eyebrow">主题五 · 合同与条款</p>
      <h1>合同里一个词，<br /><em>可能就是一笔钱</em></h1>
      <p class="lead">
        外贸合同最贵的往往不是长难句，而是一个没说清的地方：<span class="en">FOB</span> 后面没写港口、索赔期写「尽快」、
        付款写「收到货后付」、违约金没有上限。这个主题从报价到 PI 开始，拆 Incoterms 2020、付款方式、检验索赔、
        交期违约与合同措辞——六个模块，每个都对照「这样写 / 有风险 / 原因」。
      </p>
      <div class="hero-actions">
        <a class="btn" href="/contracts/quote">从「报价到 PI」开始 →</a>
        <a class="btn btn--ghost" href="/contracts/terms">先查 30 条合同术语</a>
        <a class="btn btn--ghost" href="/contracts/phrases">60 条条款句式</a>
      </div>
      <div class="stats">
        <div class="stat"><b>6</b><span>模块</span></div>
        <div class="stat"><b>8</b><span>模板</span></div>
        <div class="stat"><b>60</b><span>句式</span></div>
        <div class="stat"><b>30</b><span>术语词条</span></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>三条写条款的原则</h2>
        <span class="hint">模糊是靠「写全」消除的，不是靠「关系好」</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>一笔订单的条款骨架</h2>
        <span class="hint">从报价到履约，按这个顺序把该锁的事锁死</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>六个模块</h2>
        <span class="hint">按签单与履约的先后顺序排</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>六个常用 Incoterms 一表看完</h2>
        <span class="hint">详细卡片与误用见 <a href="/contracts/incoterms">模块 02</a></span>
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
        建议按 01 → 06 的顺序看。每个模块读完，去 <a href="/contracts/templates">8 份条款模板</a> 找对应那篇改成自己的产品与条款，
        遇到术语直接查 <a href="/contracts/terms">30 条术语速查</a>；发 PI 或改条款前过一遍 <a href="/contracts/checklist">12 项清单</a>，
        最后做 <a href="/contracts/quiz">10 题情景自测</a>。
      </div>
    </div>
  </section>
""" % (pr, five, mods, incos, faq)
    T.write('contracts/index', T.doc(CFG, '/contracts/', '合同与条款 · 外贸英语学习站',
        '外贸英语主题五：报价到 PI、Incoterms 2020 六个常用术语、付款条款（T/T、L/C、D/P、O/A）、检验与索赔期、交期违约与不可抗力、合同往来措辞；6 模块、8 模板、60 句式、30 术语、12 项清单与 10 题自测。', main))


# =====================================================================  M1 从报价到 PI
def build_quote():
    toc = [('fields', '报价单 12 字段'), ('validity', '有效期与调价'), ('pi', 'PI 与报价单'), ('confirm', '签回确认'), ('errors', '中式纠错'), ('before', '发 PI 前 3 查')]
    secs = []
    secs.append(h2('fields', '01', '报价单的 12 个字段：缺一个就留一个口子') + table(
        ['字段', '写法', '缺了会怎样'], [
            ['<b>产品与型号</b>', '<span class="en">36W LED panel, BL-P36-40K</span>', '同瓦数不同型号，到货对不上'],
            ['<b>规格</b>', '尺寸、色温、显指、驱动、质保', '验货时各说各话'],
            ['<b>数量 / MOQ</b>', '<span class="en">MOQ 500 pcs; price for 500 / 1,000 / 3,000</span>', '客户按低价量下单'],
            ['<b>单价与币种</b>', '<span class="en">USD 12.40 per piece</span>', '漏币种或漏「每件」'],
            ['<b>贸易术语与地点</b>', '<span class="en">FOB Ningbo, Incoterms® 2020</span>', '费用与风险分界不清'],
            ['<b>交期</b>', '<span class="en">35 days after receipt of deposit and signed PI</span>', '起算点含糊'],
            ['<b>付款方式</b>', '<span class="en">30% T/T deposit, 70% against copy of B/L</span>', '尾款节点可争'],
            ['<b>有效期</b>', '<span class="en">Valid until 30 April 2026</span>', '涨价后客户拿旧价压你'],
            ['<b>包装</b>', '每箱数量、毛净重、托盘/木箱', '装柜数量与费用争议'],
            ['<b>报价依据</b>', '汇率、原材料、数量假设', '原材料涨了没法解释'],
            ['<b>检验方式</b>', '<span class="en">AQL 2.5 major / 4.0 minor</span>', '「质量有问题」无法判定'],
            ['<b>联系人与有效期</b>', '谁报的、何处可询', '客户找不到对接人'],
        ]))
    secs.append(h2('validity', '02', '有效期与调价：给自己留一条退路') + p('报价不是承诺一辈子。写清<strong>有效期 + 价格基础</strong>，到期后才有得谈。') + table(
        ['情形', '可以怎么说'], [
            ['<b>写有效期</b>', '<span class="en">This quotation is valid until 30 April 2026 and is based on current raw-material prices and an exchange rate of USD/CNY 7.20.</span>'],
            ['<b>到期提醒</b>', '<span class="en">Our previous quotation expired on 30 April. Prices for the 36W panel have moved by about 4% since then — I can reissue the offer for you.</span>'],
            ['<b>原材料波动</b>', '<span class="en">Prices are firm for 30 days. After that, they will be adjusted to the chip price at the time of order, and we will confirm before production.</span>'],
            ['<b>客户拿旧价压</b>', '<span class="en">I wish I could hold the old price, but the chip cost changed after April. What I can do is hold the current price until 30 May.</span>'],
        ]))
    secs.append(h2('pi', '03', 'PI 与报价单：一个是邀请，一个是确认') + table(['', 'Quotation 报价单', 'Proforma Invoice 形式发票'], [
        ['<b>作用</b>', '告知价格与条件，邀请下单', '买方付款/开证的依据，确认订单内容'],
        ['<b>编号</b>', '<span class="en">QT-2026-0418</span>', '<span class="en">PI-2026-0418</span>'],
        ['<b>关键句</b>', '<span class="en">This is an offer, not a contract.</span>', '<span class="en">This PI becomes binding once signed by the buyer and the deposit is received.</span>'],
    ]) + mail(
        [('Subject', 'PI-2026-0418 · 36W panel · Weber Retail'), ('附件', 'PI-2026-0418.pdf（一页）')],
        ['Hi Anna,',
         'Please find PI-2026-0418 attached for 1,000 pcs of the 36W LED panel at USD 12.40 per piece, FOB Ningbo (Incoterms® 2020).',
         'Payment: 30% T/T deposit, 70% against copy of B/L. Lead time: 35 days after receipt of the deposit and your signed PI.',
         'The PI is valid until 30 April 2026. Please sign and return it, and we will send the invoice for the deposit the same day.'],
        'PI 发出就三件事：产品与条款写全、要求签回、把下一步（付定金）说明白。'))
    secs.append(h2('confirm', '04', '客户口头同意之后：三件事要落纸') + steps([
        ('确认价格与条件', '把聊定的价格、数量、术语、付款重复一遍，请对方回一句 <span class="en">Confirmed</span>。'),
        ('确认交期起算', '「收到定金且签回 PI 后 35 天」——不要只写「35 天」或「尽快」。'),
        ('确认 PI 编号与有效期', '之后所有付汇、开证、催货都以这个编号为准。'),
    ]))
    secs.append(errs('errors', '05', '中式纠错：报价与 PI', [
        [b('Price: USD 12.4. Delivery: ASAP.'), g('USD 12.40 per piece, FOB Ningbo (Incoterms® 2020). Lead time: 35 days after receipt of deposit and signed PI.'), '「尽快」不能当交期写；数字、术语、起算点要齐'],
        [b('The price is valid forever / no time limit.'), g('This quotation is valid until 30 April 2026.'), '不写永久有效；给自己留调价空间'],
    ]))
    secs.append(h2('before', '06', '发报价或 PI 前 3 查') + callout('tip', '30 秒自检', '① 每个数字都有单位（USD、per piece、pcs、days）；② 术语写全三件套（术语 + 地点 + Incoterms® 2020）；③ 有效期、交期起算点、付款节点都写了。'))
    T.module_page(CFG, 'quote', title='从报价到 PI：报价单字段、有效期与签回确认 · 外贸英语学习站',
        desc='报价单 12 个字段、有效期与调价、PI 与报价单的区别、PI 邮件范文、签回确认三件事与前 3 查。',
        eyebrow='模块 01 · 合同与条款', h1='从报价到 PI', toc=toc, secs=secs,
        lead='报价单和 PI 是两件事：前者是<strong>邀请</strong>，后者是<strong>确认</strong>。把 12 个字段、有效期与交期起算点写全，省掉后面八成的扯皮——很多纠纷其实在报价那封邮件里就埋下了。',
        prev=('/contracts/', '主题首页'), next_=('/contracts/incoterms', 'Incoterms 2020'))


# =====================================================================  M2 Incoterms 2020
def build_incoterms():
    toc = [('cards', '六张速查卡'), ('choose', '怎么选'), ('location', '写全三件事'), ('mistakes', '常见误用'), ('errors', '中式纠错'), ('talk', '谈判小句')]
    secs = []
    cards_rows = []
    data = [
        ('EXW', 'Ex Works', '卖方所在地（工厂/仓库）', '买方承担出口报关与全部运费保险', '买方自提、样品', 'The goods are made available at our factory; the buyer handles export clearance and all freight.'),
        ('FOB', 'Free On Board', '货物装上买方指定船舶时（装运港）', '卖方负责出口报关与装船，海运费买方付', '海运整柜/拼箱', 'Risk passes when the goods are on board the vessel at Ningbo; the buyer pays the ocean freight.'),
        ('CFR', 'Cost and Freight', '装船时（装运港）', '卖方付海运费到目的港；风险在装船时已转移', '海运，卖方付运费', 'We pay the ocean freight to Hamburg, but risk passes when the goods are loaded on board in Ningbo.'),
        ('CIF', 'Cost, Insurance and Freight', '装船时（装运港）', '卖方付海运费 + 按合同价 110% 投保 ICC(C) 最低险别', '海运，卖方付运费+保险', 'We cover the freight and insurance to Hamburg at 110% of the invoice value, ICC(C) minimum.'),
        ('DAP', 'Delivered at Place', '运抵指定目的地、待卸货时', '卖方付到目的地运费；进口清关与关税由买方办', '空运/陆运/门到门', 'We deliver to your warehouse in Leeds, ready for unloading; import clearance and duties are on your side.'),
        ('DDP', 'Delivered Duty Paid', '运抵指定目的地、已办进口清关', '卖方付全部运保、进口关税与清关（卖方需能合规办）', '卖方能办进口清关时', 'We clear the goods for import and pay duties; the buyer only unloads.'),
    ]
    for code, name, risk, cost, use, sample in data:
        cards_rows.append('<div class="card">\n  <span class="kicker">Incoterms® 2020 · %s</span>\n  <h3>%s</h3>\n  <p><b>风险转移</b>：%s</p>\n  <p><b>费用与手续</b>：%s</p>\n  <p><b>常用</b>：%s</p>\n  <p class="en" style="font-size:13px">%s</p>\n</div>' % (code, name, risk, cost, use, sample))
    secs.append(h2('cards', '01', '六张速查卡：风险在哪一刻转移') + '<div class="grid grid--2">\n' + '\n'.join(cards_rows) + '\n</div>\n' + callout('tip', '只记两条线', '① FOB / CFR / CIF：风险都在<strong>装船时</strong>转移，差别只在卖方付不付海运费、买不买保险。② DAP / DDP：风险都在<strong>目的地</strong>，差别只在进口清关与关税谁办。'))
    secs.append(h2('choose', '02', '怎么选：按运输方式和谁办进口清关') + table(['情形', '常用术语', '理由'], [
        ['<b>海运整柜 / 拼箱</b>', 'FOB / CFR / CIF', '港口装船作为明确的分界点；卖方能控的通常只到装船'],
        ['<b>空运、快递、样品</b>', 'EXW / FCA / DAP（不用 FOB）', 'FOB 只适用于海运或内河运输；空运用 FOB 是误用'],
        ['<b>门到门、买方不熟悉进口</b>', 'DAP', '卖方送到门口，进口清关仍由买方（在当地更合规）'],
        ['<b>卖方能合规办进口清关</b>', 'DDP', '卖方承担关税与清关；做不到就别答应 DDP'],
    ]))
    secs.append(h2('location', '03', '写全三件事：术语 + 地点 + 版本') + table(['写法', '对不对', '说明'], [
        ['<span class="good">FOB Ningbo, Incoterms® 2020</span>', '对', '术语 + 装运港 + 版本，完整'],
        ['<span class="bad">FOB</span>', '错', '没地点：是 Ningbo、Shanghai 还是别的？'],
        ['<span class="bad">FOB China</span>', '不严谨', '地点要具体到港口或地点；「China」不是交货地点'],
        ['<span class="bad">CIF Hamburg price</span>', '不完整', '没写版本；正式条款应写 Incoterms® 2020'],
        ['<span class="good">DAP 12 King Street, Leeds, Incoterms® 2020</span>', '对', 'DAP/DDP 要写到具体地址'],
    ]))
    secs.append(h2('mistakes', '04', '四个最常见的误用') + table(['误用', '为什么错', '应改成'], [
        ['<b>空运用 FOB</b>', 'FOB 只适用海运/内河；空运没有「装船」', '空运/快递用 FCA、DAP 或 DDP'],
        ['<b>以为 CIF 含一切险</b>', 'CIF 下卖方只须按 110% 投保 ICC(C) 最低险别', '要一切险（A 险）就在合同里写明，或改报 CIP'],
        ['<b>答应做不到的 DDP</b>', '卖方若无法在进口国合规清关、纳税，DDP 条款无法履行', '改 DAP（买方清关）或由当地代理处理'],
        ['<b>用 EXW 却由卖方办出口报关</b>', 'EXW 下出口报关是买方义务；实际操作中卖方代办属现实安排，应在合同写明', '出口由卖方办就选 FCA；或在合同写明代办出口手续与费用'],
    ]))
    secs.append(errs('errors', '05', '中式纠错：Incoterms', [
        [b('FOB price for air freight to London.'), g('DAP London (Incoterms® 2020), by air.'), 'FOB 只适用海运/内河；空运改 DAP/FCA'],
        [b('CIF Hamburg, insurance for all risks included.'), g('CIF Hamburg, Incoterms® 2020; we will insure at 110% of invoice value, ICC(C). If you need ICC(A), we can quote CIP.'), 'CIF 只要求最低险别；要全险须另行约定'],
    ]))
    secs.append(h2('talk', '06', '谈判小句：客户只想 DDP 怎么办') + callout('', '不硬接，给替代', '<span class="en">DDP would require us to clear customs and pay duties in your country, which we cannot do compliantly. What I can offer is DAP to your warehouse — the freight is on us and your broker handles import clearance. If DDP is a must, I can ask our local agent to quote the clearance and duties separately.</span>'))
    T.module_page(CFG, 'incoterms', title='Incoterms 2020：六张速查卡与常见误用 · 外贸英语学习站',
        desc='Incoterms 2020 常用六个术语 EXW/FOB/CFR/CIF/DAP/DDP 速查卡：风险转移点、费用与手续、怎么选、写全术语+地点+版本、四个常见误用。',
        eyebrow='模块 02 · 合同与条款', h1='Incoterms 2020：六张速查卡', toc=toc, secs=secs,
        lead='Incoterms 只回答四个问题：<strong>谁付运费、谁买保险、风险在哪一刻转移、谁办清关</strong>。六个最常用的术语做成六张卡，每张只记「分界点」和「一句例句」；写不全三件事（术语 + 地点 + 版本），等于没写。',
        prev=('/contracts/quote', '从报价到 PI'), next_=('/contracts/payment', '付款条款'))


# =====================================================================  M3 付款条款
def build_payment():
    toc = [('tt', 'T/T 比例与节点'), ('lc', 'L/C 要点'), ('dp', 'D/P 与 O/A'), ('compare', '四种方式对照'), ('errors', '中式纠错'), ('rules', '写付款条款 4 条')]
    secs = []
    secs.append(h2('tt', '01', 'T/T：比例写清，节点写死') + table(['结构', '怎么写', '谁的风险'], [
        ['<b>30% 定金 + 70% 见提单副本</b>', '<span class="en">30% T/T deposit within 5 days after PI signed; 70% against copy of B/L.</span>', '双方各担一半，最常见'],
        ['<b>100% 发货前</b>', '<span class="en">100% T/T before shipment.</span>', '卖方零风险，买方压力大'],
        ['<b>O/A 账期</b>', '<span class="en">100% T/T 60 days after B/L date.</span>', '卖方担全部收款风险，需信保或压价'],
    ]) + callout('tip', '尾款节点别写「到货后」', '<span class="en">after arrival</span> 有运输与清关的变数；写 <span class="en">against copy of B/L</span>（见提单副本）或 <span class="en">after B/L date</span>（提单日后 X 天），以单证日期为锚点。'))
    secs.append(h2('lc', '02', 'L/C：五个要点与常见的软条款') + table(['要点', '开证要求 / 句型'], [
        ['<b>类型</b>', '<span class="en">irrevocable documentary credit at sight</span>（不可撤销即期跟单信用证）'],
        ['<b>金额</b>', '<span class="en">for USD 12,400.00, tolerance ±5%</span>（写清是否容许溢短装）'],
        ['<b>有效期与交单地</b>', '<span class="en">valid for negotiation in China until 15 June 2026</span>（到期地点应在受益人所在国）'],
        ['<b>最迟装运期</b>', '<span class="en">latest shipment date: 20 May 2026</span>'],
        ['<b>费用</b>', '<span class="en">all banking charges outside China are for the applicant\'s account</span>'],
    ]) + table(['软条款 / 风险点', '为什么危险', '改证怎么说'], [
        ['证书由开证申请人出具或会签', '是否出证、何时出证全在对方手里', '<span class="en">We would need the inspection certificate issued by a third-party inspection company (e.g. SGS), not by the applicant.</span>'],
        ['生效条款：须等进口许可证批准后生效', '证开出来却不能用，交期却开始算', '<span class="en">Please have the credit effective upon issue.</span>'],
        ['交单地设在开证行所在国', '单据在途过期，任对方拿捏', '<span class="en">Please make the credit available for negotiation in China.</span>'],
    ]))
    secs.append(h2('dp', '03', 'D/P 与 O/A：先给单还是先给货') + table(['方式', '怎么运作', '条款写法'], [
        ['<b>D/P（付款交单）</b>', '银行在买方付款后才交单，买方拿到单据才能提货', '<span class="en">Payment by documents against payment (D/P) at sight.</span>'],
        ['<b>O/A（赊销）</b>', '先给单、后付钱，卖方全靠信用', '<span class="en">100% T/T 60 days after B/L date, against bank guarantee / credit insurance.</span>'],
    ]) + callout('warn', '赊账不是免费', 'O/A 账期本质是你借钱给客户。写清 <span class="en">from B/L date</span>，并配信用保险（如中国信保）或银行保函；没有保障的账期，宁可不接。'))
    secs.append(h2('compare', '04', '四种付款方式对照') + table(['方式', '谁担风险', '典型场景', '一句话写法'], [
        ['<b>T/T 定金+尾款</b>', '双方分担', '首单、中小额', '<span class="en">30% deposit, 70% against copy of B/L</span>'],
        ['<b>L/C 即期</b>', '银行信用作担保', '大额、新客户、有开证要求', '<span class="en">Irrevocable L/C at sight</span>'],
        ['<b>D/P</b>', '卖方担到付款前', '客户不肯开证、金额中等', '<span class="en">D/P at sight</span>'],
        ['<b>O/A 账期</b>', '卖方全担', '老客户、长期合作', '<span class="en">T/T 60 days after B/L date</span>'],
    ]))
    secs.append(errs('errors', '05', '中式纠错：付款', [
        [b('30% deposit, balance after delivery.'), g('30% T/T deposit; 70% against copy of B/L.'), '「after delivery」太含糊，交付与到货各有解释；用提单副本作节点'],
        [b('Payment: L/C. Client asks bank to write the inspection certificate.'), g('Please have the credit issued as an irrevocable L/C at sight, available for negotiation in China; the inspection certificate to be issued by an independent inspection company.'), '不说清类型与交单地，软条款就有空间'],
    ]))
    secs.append(h2('rules', '06', '写付款条款 4 条') + steps([
        ('百分比写全', '30% + 70% = 100%；溢短装另写公差。'),
        ('节点用单证锚定', '「见提单副本」「提单日后 X 天」「开证后 X 天」；不写「到货后」。'),
        ('费用归属写明', '开证费、议付费、电汇费、海外银行费用谁承担。'),
        ('算一次全款', '定金 + 尾款 × 数量 × 单价 = 发票总额；留一份对账用的算式。'),
    ]))
    T.module_page(CFG, 'payment', title='付款条款：T/T、L/C、D/P 与 O/A · 外贸英语学习站',
        desc='外贸付款条款写法：T/T 定金比例与节点、L/C 即期不可撤销要点与常见软条款、D/P 与 O/A 账期、四种方式对照与写付款条款 4 条。',
        eyebrow='模块 03 · 合同与条款', h1='付款条款', toc=toc, secs=secs,
        lead='付款条款回答两个问题：<strong>先给多少钱，剩下的什么时候给</strong>。T/T、L/C、D/P、O/A 没有绝对的好坏，只有风险落在谁身上；写清百分比、锚定单证日期，比争论「客户信用好不好」有用得多。',
        prev=('/contracts/incoterms', 'Incoterms 2020'), next_=('/contracts/inspection', '检验与索赔'))


# =====================================================================  M4 检验与索赔
def build_inspection():
    toc = [('aql', 'AQL 与抽样'), ('inspect', '验货安排'), ('claim', '索赔期'), ('remedy', '三种补救'), ('errors', '中式纠错'), ('claimmail', '异议信示例')]
    secs = []
    secs.append(h2('aql', '01', 'AQL：把「质量合格」写成可检验的标准') + p('<span class="en">AQL</span>（Acceptable Quality Limit）是抽样验收的通用尺度。合同里写清<strong>标准、检验项目、缺陷分类、AQL 值</strong>，比写「质量良好」有用一万倍。') + table(
        ['元素', '写法示例', '说明'], [
            ['<b>抽样标准</b>', '<span class="en">sampling per ISO 2859-1 (ANSI/ASQ Z1.4)</span>', '写标准与一般检验水平（如 II）'],
            ['<b>缺陷分类</b>', '<span class="en">critical / major / minor</span>', '致命（安全）/ 主要（功能外观）/ 轻微'],
            ['<b>AQL 值</b>', '<span class="en">AQL 0 critical, 2.5 major, 4.0 minor</span>', '常见：major 2.5、minor 4.0；按产品风险定'],
            ['<b>检验项目</b>', '外观、尺寸、色温、功率、通电测试、包装', '写测试条件（如 220V 通电 30 分钟）'],
            ['<b>判定</b>', '<span class="en">a lot is accepted if the number of defects found does not exceed the AQL limit</span>', '写清谁判定、结果有异议怎么复核'],
        ]) + callout('tip', 'AQL 不是「不良率百分比」', '它是<strong>抽样验收</strong>用的质量水平：批次小于 AQL 对应的数就收。写进合同前确认：AQL 针对哪个缺陷级别、按什么标准抽样、一般检验水平是哪一级。'))
    secs.append(h2('inspect', '02', '验货安排：谁、何时、在哪、花谁的钱') + table(
        ['选项', '写什么', '注意'], [
            ['<b>出货前验货</b>', '<span class="en">pre-shipment inspection at the seller\'s factory</span>', '最常用；在包装前后、出货前 7 天内'],
            ['<b>第三方检验</b>', '<span class="en">by an independent inspection company (SGS / BV / TÜV)</span>', '费用归属写明：买方付，或不合格时卖方付'],
            ['<b>装运港 / 目的港</b>', '<span class="en">inspection at loading port / at destination</span>', '前者出货前心里有底；后者到货才发现，争议大'],
            ['<b>客户来验厂</b>', '<span class="en">Your team is welcome to audit our factory before the order, at a time to be agreed 5 working days in advance.</span>', '安排接待与场所；不作冠冕堂皇的保证'],
        ]))
    secs.append(h2('claim', '03', '索赔期：日历天 + 起算日 + 证据') + table(
        ['写法', '是否清楚', '说明'], [
            ['<span class="good">within 15 calendar days after arrival at the destination port</span>', '清楚', '有天数和起算日'],
            ['<span class="good">within 30 days after the date of the bill of lading</span>', '清楚', '到货慢时可能不够用，需谨慎'],
            ['<span class="bad">as soon as possible / promptly</span>', '不清楚', '无法计算，也难执行'],
            ['<span class="bad">no claim accepted after delivery</span>', '不清楚', '到货当天就说？不现实'],
        ]) + p('同时写<strong>索赔需要什么</strong>：书面通知、照片或视频、验货报告、保留原包装或样品。证据不全可以要求补充，但要在合理期限内。'))
    secs.append(h2('remedy', '04', '三种补救：补货、折价、退货') + table(
        ['协商结果', '常见措辞', '什么时候选'], [
            ['<b>补货 / 换货</b>', '<span class="en">replace the defective units free of charge in the next shipment</span>', '问题可修复、后续有订单'],
            ['<b>折价 / 贷记单</b>', '<span class="en">a price reduction of 3% on the affected lot, by credit note</span>', '轻微缺陷、买方可用'],
            ['<b>退货退款</b>', '<span class="en">return the affected lot at our cost and refund the paid amount</span>', '严重不符、无法使用；运费与保险要写明'],
        ]) + steps([
            ('先确认事实', '数量、批次、照片、检验报告；不争情绪，先确认是哪一批哪一部分。'),
            ('再给方案', '书面给出 1–2 个可选方案（补货 / 折价），附预计时间与费用。'),
            ('最后定上限', '补救不扩大：单次索赔以该批次货款为限，写进条款省得无限连带。'),
        ]))
    secs.append(errs('errors', '05', '中式纠错：检验与索赔', [
        [b('The goods quality must be very good. If not, we will claim.'), g('AQL 0 critical, 2.5 major, 4.0 minor per ISO 2859-1, level II. Claims: within 15 calendar days after arrival at destination, in writing with photos and a survey report.'), '「质量很好」不可检验；把标准、抽样、期限、证据写成流程'],
        [b('You can claim anytime after you find the problem.'), g('Any claim must be notified in writing within 15 calendar days after arrival at the destination port.'), '没有期限的索赔条款 = 无限期风险'],
    ]))
    secs.append(h2('claimmail', '06', '质量异议信：先事实，后方案') + mail(
        [('Subject', 'Quality claim · Order BL-2026-0418 · 36W panel'), ('What to attach', '照片 5 张（含批次标签）、检验报告 1 份、装箱单')],
        ['Hi Anna,',
         'Thank you for your feedback about the 36W panel in your last shipment. We have reviewed your photos and the inspection report and confirmed that 37 pcs in lot 3 (PKG 41–44) are 2700K instead of 4000K.',
         'We are sorry for the mix-up. Two options for you: (1) we replace the 37 pcs free of charge in your next shipment, or (2) a 4% credit note on the affected lot. Please let us know which you prefer.',
         'Attached are the packing records and the corrected labels for your reference.'],
        '异议信按「确认事实 → 道歉 → 两个方案 → 附件」四步，不写「可能是你们用错了」这类反问。'))
    T.module_page(CFG, 'inspection', title='质量、检验与索赔期：AQL、验货与补救 · 外贸英语学习站',
        desc='外贸合同检验与索赔条款：AQL 抽样与缺陷分类、出货前验货与第三方检验、索赔期的日历天数与起算日、补货折价退货三种补救与质量异议信范文。',
        eyebrow='模块 04 · 合同与条款', h1='质量、检验与索赔期', toc=toc, secs=secs,
        lead='「质量合格」是个形容词，不是条款。写清<strong>AQL 与抽样标准、验货时点、索赔的日历天数与起算日、三种补救方式</strong>，质量争议才有一个可以对照的流程，而不是谁的嗓门大。',
        prev=('/contracts/payment', '付款条款'), next_=('/contracts/delivery', '交期与违约'))


# =====================================================================  M5 交期、违约与不可抗力
def build_delivery():
    toc = [('start', '交期起算点'), ('delay', '迟延通知与违约金'), ('fm', '不可抗力'), ('dispute', '适用法与争议解决'), ('errors', '中式纠错'), ('dates', '卖方要守的 3 个时间点')]
    secs = []
    secs.append(h2('start', '01', '交期起算点：从哪一天开始算') + table(
        ['写法', '是否推荐', '说明'], [
            ['<span class="good">within 35 days after receipt of the 30% deposit and our receipt of the signed PI, whichever is later</span>', '推荐', '两个前提都满足才开始算'],
            ['<span class="good">within 35 days after your confirmation of the artwork/sample</span>', '推荐', '有样品/确认稿的订单'],
            ['<span class="bad">delivery in 35 days / ASAP</span>', '不写', '起算点缺失，客户从下单日算，你从收款日算'],
            ['<span class="bad">35 working days</span>（未写谁的日历）', '慎用', '双方节假日不同；写清「seller\'s working days」或改用日历天'],
        ]) + callout('tip', '把节假日写进去', '春节、长假前交货：<span class="en">Lead time is calculated in calendar days, excluding the Chinese New Year holiday (8–20 February 2026), during which the factory is closed.</span>'))
    secs.append(h2('delay', '02', '迟延通知与违约金：写上限，不写天价') + table(
        ['条款', '示例措辞', '要点'], [
            ['<b>通知义务</b>', '<span class="en">If we foresee a delay, we will notify you in writing within 48 hours of becoming aware, with the reason and a revised delivery date.</span>', '先通知、后解释；越早越能一起改计划'],
            ['<b>违约金（LD）</b>', '<span class="en">If delivery is delayed for reasons not attributable to the buyer, we pay liquidated damages of 0.3% of the value of the delayed goods per week, up to a maximum of 5% of the contract value.</span>', '按周计、设上限（常见 3%–10%），写清计算基数'],
            ['<b>上限后的救济</b>', '<span class="en">If the delay exceeds 6 weeks, the buyer may cancel the delayed portion and receive a refund for goods not delivered.</span>', '解除不是自动的，写清触发条件'],
            ['<b>合理免责情形</b>', '<span class="en">Delays caused by the buyer\'s late confirmation, late payment or changed specifications will extend the lead time accordingly.</span>', '买方的配合义务也要写'],
        ]))
    secs.append(h2('fm', '03', '不可抗力：通知、证明、后果三件套') + mail(
        [('Clause', 'Force Majeure'), ('Where', '合同第 X 条或主合同附件')],
        ['A party affected by an event of force majeure (including but not limited to natural disasters, epidemics, war, civil unrest, government actions, or major power or transport disruption) shall notify the other party in writing within 15 days of the event, providing reasonable evidence issued by a competent authority or chamber of commerce.',
         'The affected party\'s obligations shall be suspended for the duration of the event. If the event continues for more than 60 days, either party may terminate the affected order and the buyer shall pay for the goods already delivered.',
         'Force majeure does not include ordinary market price fluctuation, the seller\'s own supplier or subcontractor default, or late payment.'],
        '不可抗力不是「我不想交货」的挡箭牌：<strong>通知 + 证明 + 持续多久怎么办</strong>三件套齐了，法院/仲裁才认。'))
    secs.append(h2('dispute', '04', '适用法与争议解决：三选一，写清楚') + table(
        ['条款', '可写什么', '说明'], [
            ['<b>适用法</b>', '<span class="en">This contract is governed by the laws of the People\'s Republic of China.</span>', '写一个国家/地区的法律；不写「international law」'],
            ['<b>仲裁</b>', '<span class="en">Any dispute shall be submitted to CIETAC (or SIAC / HKIAC) for arbitration, in accordance with its rules then in force.</span>', '写机构、规则、地点、语言；仲裁一裁终局'],
            ['<b>诉讼</b>', '<span class="en">The courts at the defendant\'s domicile shall have jurisdiction.</span>', '写管辖法院；跨国判决执行较难'],
            ['<b>语言</b>', '<span class="en">The working language of the arbitration shall be English.</span>', '中英文本不一致时写明以哪种为准'],
        ]))
    secs.append(errs('errors', '05', '中式纠错：交期与违约', [
        [b('Delivery: ASAP after payment.'), g('Lead time: 35 calendar days after receipt of the 30% deposit and signed PI, excluding the Chinese New Year holiday.'), '「ASAP」不是期限；起算点与节假日都写上'],
        [b('If you delay, we will cancel the order and ask for full compensation.'), g('Liquidated damages: 0.3% of the value of the delayed goods per week, capped at 5% of the order value. If delay exceeds 6 weeks, the buyer may cancel the delayed portion.'), '违约条款要有计算基数、比例、上限与触发条件'],
    ]))
    secs.append(h2('dates', '06', '卖方要守的 3 个时间点') + steps([
        ('T-7 天 · 内部预警', '生产或订舱环节有变数，48 小时内书面告知客户，附新日期与原因，不等客户来问。'),
        ('T 日 · 交接船/交运', '提供提单 / 运单号、装箱单、发票；当天发 shipment notice 给客户。'),
        ('T+ 延迟通知', '一旦确认要迟延，先通知再谈责任；主动给「补救 + 违约金按约」的方案，比拖到客户发律师函便宜。'),
    ]))
    T.module_page(CFG, 'delivery', title='交期、违约与不可抗力：条款怎么写 · 外贸英语学习站',
        desc='外贸合同交期与违约条款：交期起算点与节假日、迟延通知义务、违约金计算与上限、不可抗力条款范文（通知/证明/后果）、适用法与仲裁条款。',
        eyebrow='模块 05 · 合同与条款', h1='交期、违约与不可抗力', toc=toc, secs=secs,
        lead='交期条款写不好，主要因为两件事：<strong>起算点没写、后果没上限</strong>。起算点写「收到定金且确认 PI 后」，违约写「按周计、设上限、超期可解除」，不可抗力写「通知 + 证明 + 持续多久怎么办」。',
        prev=('/contracts/inspection', '检验与索赔'), next_=('/contracts/wording', '合同措辞'))


# =====================================================================  M6 合同往来措辞
def build_wording():
    toc = [('verbs', 'shall / must / may'), ('vague', '模糊词黑名单'), ('object', '提异议与改一条'), ('variation', '确认接受与变更'), ('errors', '中式纠错'), ('tips', '条款邮件的 4 步')]
    secs = []
    secs.append(h2('verbs', '01', 'shall / must / may：三个动词，三种命运') + table(
        ['词', '含义', '例句', '后果'], [
            ['<b>shall</b>', '合同约定的义务（= 必须做）', '<span class="en">The seller shall deliver the goods within 35 days after receipt of the deposit.</span>', '不做即违约'],
            ['<b>must</b>', '硬性要求 / 先决条件', '<span class="en">All claims must be notified in writing within 15 days after arrival.</span>', '常与期限/条件连用'],
            ['<b>may</b>', '权利 / 许可（可做可不做）', '<span class="en">The buyer may cancel the delayed portion after 6 weeks.</span>', '不做的后果由对方承担'],
            ['<b>may not / shall not</b>', '禁止', '<span class="en">The buyer shall not resell the goods in the EU without CE marking.</span>', '越权即违约'],
            ['<b>will</b>', '意向性表述，多用于往来/承诺', '<span class="en">We will send the revised PI today.</span>', '邮件承诺可用；正式条款用 shall'],
        ]) + callout('tip', '别用「should」', '条款里 <span class="en">should</span> 是建议，不是义务；把义务写成 <span class="en">should</span>，对方可以不做。'))
    secs.append(h2('vague', '02', '模糊词黑名单：换成能计算的东西') + table(
        ['别写', '改成'], [
            [b('as soon as possible / ASAP / promptly'), g('within 5 business days after … / by 30 April 2026')],
            [b('reasonable time'), g('within 15 calendar days after arrival at the destination port')],
            [b('good quality / acceptable quality'), g('as per the approved sample and AQL 2.5 major / 4.0 minor')],
            [b('market price'), g('the price in this quotation, fixed until 30 April 2026')],
            [b('some defects are allowed'), g('the defect rate shall not exceed the AQL stated in this contract')],
            [b('best efforts / try our best'), g('we shall use reasonable efforts to, and in any event notify you within 48 hours')],
            [b('and so on / etc.'), g('列全或加一句 “including but not limited to”')],
        ]))
    secs.append(h2('object', '03', '提异议与改一条：给替代，不硬顶') + table(
        ['场景', '别写', '可以这样写'], [
            ['<b>不同意一条</b>', b('We cannot accept this clause.'), '<span class="en">We can accept this clause if the liability is capped at 5% of the contract value.</span>'],
            ['<b>要求删改</b>', b('Please delete this clause.'), '<span class="en">Could we replace the inspection clause with the version below? We have attached the wording.</span>'],
            ['<b>对方要求不合理</b>', b('Your requirement is impossible.'), '<span class="en">We would struggle to meet that date. What we can commit to is delivery by 20 May; would that work for your schedule?</span>'],
            ['<b>确认让步</b>', b('OK, as you wish.'), '<span class="en">We can agree to the 60-day claim period, provided the claim is supported by a third-party inspection report.</span>'],
        ]))
    secs.append(h2('variation', '04', '确认接受与变更：口头不算，书面才算') + mail(
        [('Subject', 'RE: PI-2026-0418 — confirmation of revised delivery date'), ('Purpose', '一封邮件把口头确认变书面变更')],
        ['Hi Anna,',
         'This email confirms our agreement today: the delivery date for PI-2026-0418 is revised from 20 May to 27 May 2026, with no change to price or other terms.',
         'All other terms of PI-2026-0418 remain unchanged. If this matches your understanding, please reply “Confirmed” and we will update the PI.',
         'Best regards,<br />Lin Tao · Brightline Lighting'],
        '变更写三条：改了什么、没改什么、请对方回复确认。并援引合同条款：<span class="en">No variation of this contract shall be effective unless made in writing and signed or confirmed by both parties.</span>'))
    secs.append(errs('errors', '05', '中式纠错：措辞', [
        [b('Seller should deliver within 30 days; buyer may pay when they feel OK.'), g('The seller shall deliver within 30 days after receipt of the deposit. The buyer shall pay the balance against copy of B/L.'), '「should」「feel OK」不是义务；付款条件要写成节点'],
        [b('We cannot accept your inspection clause. Please change.'), g('We can accept your inspection clause if the certificate is issued by an independent inspection company, not by the applicant.'), '提异议给替代方案，比「不能接受、请改」更快达成'],
    ]))
    secs.append(h2('tips', '06', '条款邮件 4 步：引用、说明、替代、确认') + steps([
        ('引用', '<span class="en">Referring to clause 5.2 of PI-2026-0418…</span> 说清改哪一条，别写「the contract says」。'),
        ('说明', '一句原因：<span class="en">the port congestion makes 20 May unrealistic</span>，不指责、不夸大。'),
        ('替代', '给出你方版本的原句：<span class="en">We propose the following wording: …</span>（英文条款原文贴出来，不加注释）。'),
        ('确认', '写明时限：<span class="en">Unless we hear otherwise by 10 May, we will proceed on that basis.</span> 并保存往来邮件。'),
    ]))
    T.module_page(CFG, 'wording', title='合同往来措辞：shall/must/may、模糊词与变更确认 · 外贸英语学习站',
        desc='外贸合同措辞：shall/must/may/may not 的差别、模糊词黑名单与替换、提异议给替代、书面确认与变更条款、条款邮件 4 步。',
        eyebrow='模块 06 · 合同与条款', h1='合同往来措辞', toc=toc, secs=secs,
        lead='合同的语言不是修辞，是<strong>分配责任</strong>。同一个意思，用 <span class="en">shall</span> 还是 <span class="en">may</span>、写 <span class="en">ASAP</span> 还是写日期，决定了出了事谁掏钱。这个模块只练两件事：把模糊换成可计算，把异议换成可接受的替代。',
        prev=('/contracts/delivery', '交期与违约'), next_=('/contracts/terms', '30 条术语'))


# =====================================================================  术语 30 条
TERMS = [
    ('Proforma Invoice (PI)', '形式发票', '订单确认与付款/开证依据；注明编号、产品、数量、价格、术语、付款、有效期。'),
    ('Commercial Invoice (CI)', '商业发票', '结汇、报关、计税的核心单据，须与合同、提单、箱单一致。'),
    ('Packing List (PL)', '装箱单', '每箱数量、毛净重、体积、托盘数；订舱与清关都要。'),
    ('Bill of Lading (B/L)', '提单', '物权凭证 + 运输合同证明；常见的「见提单副本付款」即以此为准。'),
    ('Sea Waybill / Air Waybill', '海运单 / 空运单', '不可转让的运输单据，不是物权凭证；空运常用 AWB。'),
    ('Incoterms® 2020', '国际贸易术语解释通则 2020', 'ICC 制定，规定交货、风险、费用与手续分界；必须写术语 + 地点 + 版本。'),
    ('EXW', '工厂交货', '在卖方场所交货，买方担出口报关与全部运输；买方自提常用。'),
    ('FCA', '货交承运人', '交给买方指定的承运人即完成；空运、陆运更适用。'),
    ('FOB', '装运港船上交货', '风险在装船时转移；仅适用于海运/内河运输。'),
    ('CFR', '成本加运费', '卖方付海运费到目的港，风险仍在装船时转移。'),
    ('CIF', '成本、保险费加运费', '卖方付海运费并投保 ICC(C) 最低险别（110% 发票金额）；风险装船时转移。'),
    ('CIP', '运费和保险费付至', '适用于任何运输方式；卖方按 110% 投保 ICC(A) 一切险。'),
    ('DAP', '目的地交货', '货到指定地点待卸，风险在目的地转移；进口清关由买方。'),
    ('DDP', '完税后交货', '卖方办进口清关并付关税；卖方需能在进口国合规办理。'),
    ('T/T', '电汇', '常见 30% 定金 + 70% 见提单副本；写清百分比与节点。'),
    ('L/C (Letter of Credit)', '信用证', '银行有条件付款承诺；常见「不可撤销即期跟单信用证」。'),
    ('Sight Draft / Usance Draft', '即期汇票 / 远期汇票', '即期见票即付；远期在约定日期付款（如 60 days after sight）。'),
    ('D/P', '付款交单', '买方付款后银行才交单；卖方仍担到付款前的风险。'),
    ('D/A', '承兑交单', '买方承兑汇票即取单，到期才付；风险比 D/P 高。'),
    ('O/A (Open Account)', '赊销 / 账期', '先给单后收款，如「T/T 60 days after B/L date」；需信保或保函。'),
    ('Soft Clause', '软条款', '信用证中由开证申请人单方决定付款条件的条款（如会签证书）。'),
    ('Discrepancy', '不符点', '交单与信用证条款不一致之处；银行可拒付或扣费。'),
    ('Amendment', '改证', '对已开信用证的修改；须受益人接受方生效。'),
    ('AQL', '可接受质量水平', '抽样验收的质量尺度，常与 ISO 2859-1 配套用；须写缺陷级别。'),
    ('Pre-shipment Inspection', '出货前验货', '装运前在工厂或仓库按标准抽检；第三方如 SGS/BV/TÜV。'),
    ('Claim Period', '索赔期', '提出质量异议的期限，须有日历天数与起算日（如到目的港后 15 天）。'),
    ('Credit Note', '贷记单', '折价或退款时开具的凭证，用于冲抵应收/应付。'),
    ('Force Majeure', '不可抗力', '自然灾害、疫情、战争、政府行为等；须通知 + 证明，并约定持续后果。'),
    ('Liquidated Damages (LD)', '约定违约金', '预先约定的迟延赔偿，按周/日计并设上限，如 0.3%/周，上限 5%。'),
    ('Governing Law & Arbitration', '适用法与仲裁', '写明适用哪国法与仲裁机构/规则/地点；常见 CIETAC、SIAC、HKIAC。'),
]


def build_terms():
    toc = [('terms', '30 条术语速查')]
    rows = [['<span class="en">%s</span>' % en_, '<b>%s</b>' % zh, note] for en_, zh, note in TERMS]
    secs = [h2('terms', '01', '合同与条款 30 条：按订单流程排') + p('从 PI 到纠纷处理，按一张订单的动线排的 30 个术语。每个只给「一句定义 + 什么时候用」，方便写条款时查一眼。') + table(['英文术语', '中文', '一句话说明 / 用法'], rows)]
    T.module_page(CFG, 'terms', title='合同与条款术语 30 条 · 外贸英语学习站',
        desc='外贸合同 30 条高频术语：PI、CI、B/L、Incoterms 2020、T/T、L/C、D/P、O/A、AQL、Force Majeure、LD、仲裁等，中英对照与一句话用法。',
        eyebrow='术语速查 · 30 条', h1='合同与条款 30 条', toc=toc, secs=secs,
        lead='写合同、审 L/C、回索赔时最常查的一页：<strong>30 个术语</strong>，从 PI、B/L、六个 Incoterms 到 AQL、不可抗力、违约金与仲裁，每条一句说清「是什么、什么时候用」。',
        prev=('/contracts/wording', '合同措辞'), next_=('/contracts/templates', '8 份模板库'))


# =====================================================================  模板
def build_templates():
    vars_ = [
        ('Customer', '客户称呼', 'Anna'),
        ('MyName', '你的名字', 'Lin Tao'),
        ('Company', '你的公司', 'Brightline Lighting'),
        ('Product', '产品', '36W LED panel'),
        ('Qty', '数量', '1,000 pcs'),
        ('UnitPrice', '单价', 'USD 12.40 per piece'),
        ('Incoterm', '贸易术语', 'FOB Ningbo, Incoterms® 2020'),
        ('Port', '港口 / 地点', 'Hamburg'),
        ('PaymentTerms', '付款方式', '30% T/T deposit, 70% against copy of B/L'),
        ('LeadTime', '交期', '35 days after receipt of deposit and signed PI'),
        ('PINo', 'PI 编号', 'PI-2026-0418'),
        ('ValidDate', '有效期', '30 April 2026'),
        ('ClaimDays', '索赔天数', '15 calendar days'),
        ('NewDate', '新日期', '27 May 2026'),
    ]
    tpls = [
        ('01 报价单 Cover Quotation', '字段式 · 12 项',
         '产品/规格/数量/价格/术语/交期/付款/有效期/包装/检验', '中性',
         """QUOTATION  QT-2026-0418
Date: 1 April 2026   Valid until: {{ValidDate}}

To: {{Customer}}
Product: {{Product}}
Quantity: {{Qty}}   MOQ: 500 pcs
Unit price: {{UnitPrice}}
Trade term: {{Incoterm}}
Delivery port / place: {{Port}}
Lead time: {{LeadTime}}
Payment: {{PaymentTerms}}
Packing: 20 pcs per carton; 500 pcs per pallet
Inspection: AQL 0 critical / 2.5 major / 4.0 minor per ISO 2859-1, level II
Price basis: current raw-material prices and USD/CNY 7.20
From: {{MyName}}, {{Company}}""",
         '每个数字都带单位；有效期与价格基础一起写，给自己留调价空间。'),
        ('02 PI 形式发票 · 确认段', '签回生效',
         '条款清单 + 签回句 + 下一步',
         '中性',
         """PROFORMA INVOICE  {{PINo}}
Date: 1 April 2026   Valid until: {{ValidDate}}

Buyer: {{Customer}}
Seller: {{Company}}  (Contact: {{MyName}})
Goods: {{Product}}   Quantity: {{Qty}}
Unit price: {{UnitPrice}}
Trade term: {{Incoterm}}   Place: {{Port}}
Payment: {{PaymentTerms}}
Lead time: {{LeadTime}}
Acceptance of goods: {{Port}} arrival basis; claims within {{ClaimDays}} after arrival at destination.

This PI becomes binding once signed by the buyer and the deposit is received.
Please sign and return this PI; we will send the deposit invoice the same day.""",
         'PI 发出就三件事：条款写全、要求签回、说清下一步（付定金）。'),
        ('03 报价有效期与调价通知', '到期/原材料波动',
         '提醒过期 → 新价格 → 锁价窗口',
         '中性',
         """Subject: Re: Quotation QT-2026-0418 — price update for {{Product}}

Hi {{Customer}},

Our quotation for {{Product}} expired on {{ValidDate}}. Since then, chip prices have moved, and the current price is USD 12.75 per piece, {{Incoterm}}.

I can hold this new price until {{NewDate}}. If you are close to a decision, I would recommend locking the price within this window.

Best regards,
{{MyName}} · {{Company}}""",
         '不解释不道歉，也不拖：新价 + 锁价时间。旧报价的到期日是你说「涨价」的正当依据。'),
        ('04 付款条款 · T/T 30/70', '合同条款原句',
         '比例 + 节点 + 费用归属',
         '中性',
         """Payment Terms

Buyer shall pay {{PaymentTerms}}. The deposit of {{Qty}} order value shall be paid within 5 days after this PI is signed. The balance shall be paid against the copy of the bill of lading.

All bank charges outside {{Port}}\'s country are for the buyer\'s account. Payment shall be made to the bank account stated on this PI only; any change of bank details will be confirmed by our company by phone as well as in writing.

Seller: {{Company}} · {{MyName}}""",
         '写出「见提单副本」而非「到货后」；附银行账户变更防诈骗条款一句，很实用。'),
        ('05 L/C 要点与改证请求', '开证前后可用',
         '五个要点 + 软条款改证句',
         '中性',
         """Subject: L/C for {{PINo}} — a few points to check before issuance

Hi {{Customer}},

Thank you for arranging the L/C for {{PINo}} ({{Product}}, {{Qty}}). Before it is issued, could you please check these points:

1. Type: irrevocable documentary credit at sight.
2. Amount: USD 12,400.00, tolerance ±5%.
3. Latest shipment: {{LeadTime}} — latest load date 20 May 2026.
4. Expiry and negotiation: in our country, 15 days after the latest shipment date.
5. The inspection certificate should be issued by an independent inspection company, not by the applicant.

If any of these do not match your draft, please let me know the day before issuance and I will send the exact wording.

Best regards,
{{MyName}} · {{Company}}

Re: amendment
We note that the draft requires a certificate to be issued by the applicant. We would need that changed to a certificate issued by a third-party inspection company; would you please amend the credit accordingly?""",
         '在开证前把要点发过去，比开出后改证省三天与一笔改证费。'),
        ('06 质量异议与索赔信', '事实 → 方案 → 上限',
         '确认事实 + 证据 + 两个方案',
         '中性',
         """Subject: Quality claim · {{PINo}} · {{Product}}

Hi {{Customer}},

We have reviewed your photos and the inspection report for {{Qty}} of {{Product}} and confirmed that part of the shipment does not meet the agreed specification.

We are sorry for this. Two options for you:
(1) we replace the affected units free of charge in your next shipment, or
(2) a price reduction on the affected lot by credit note.

Please let us know which you prefer. Any claim is accepted within {{ClaimDays}} after arrival at {{Port}}, with photos and a survey report attached.

Best regards,
{{MyName}} · {{Company}}""",
         '先确认事实，再给两个可选项；道歉一句即可，不推责也不无限扩大。'),
        ('07 迟延通知与交期调整', '提前告知 + 新日期',
         '原因 + 新日期 + 补救 + 违约按约',
         '中性',
         """Subject: Shipment update · {{PINo}} · new delivery date {{NewDate}}

Hi {{Customer}},

I have to let you know that the shipment for {{PINo}} ({{Qty}} of {{Product}}) will be delayed, and the new delivery date is {{NewDate}}. The cause is a delay in the driver chip supply, which we are now sourcing through a second channel.

To reduce the impact, we can ship the first 500 pcs on the original date and the balance on {{NewDate}}. Liquidated damages, if any, will be calculated under the contract.

I am sorry for the change and will update you every Monday until the goods are on board.

Best regards,
{{MyName}} · {{Company}}""",
         '迟延通知的要点：先通知、给新日期、给补救、按约提违约金；不推给「工厂」。'),
        ('08 合同条款修改往来', '引用 → 替代 → 确认',
         '一封邮件把一个词改清',
         '中性',
         """Subject: Re: {{PINo}} — proposed wording for clause 5.2

Hi {{Customer}},

Referring to clause 5.2 of {{PINo}}, we are happy to accept a claim period, provided it has a clear starting point and evidence requirement.

We propose the following wording:
"Any claim must be notified in writing within {{ClaimDays}} after arrival at the destination port, together with photos and a survey report."

All other terms of {{PINo}} remain unchanged. {{UnitPrice}}, {{Incoterm}}.

If this matches your understanding, please reply "Confirmed" and we will issue the revised PI.

Best regards,
{{MyName}} · {{Company}}""",
         '改条款三件套：引原条、贴你的原句、请对方回复 Confirmed；写明其他条款不变。'),
    ]
    T.templates_page(CFG, 'templates',
        title='合同与条款模板库 · 外贸英语学习站',
        desc='8 份合同与条款模板：报价单、PI 确认段、报价有效期与调价通知、T/T 付款条款、L/C 要点与改证请求、质量异议与索赔信、迟延通知、条款修改往来；14 个变量一次填写。',
        eyebrow='合同条款模板库 · 8 份',
        h1='8 份，<br />从报价单到改一条条款',
        lead='报价单、PI、调价通知、付款条款、L/C 要点、质量异议、迟延通知、条款修改往来。上面一排填一次，下面 8 份里的占位符会同时替换——空格和大小写按你要的来，没填的 <span class="var-hl" style="color:var(--color-brand-light);font-weight:700">{{占位符}}</span> 会高亮，提醒你别把占位符发出去。',
        note='填空内容只存在你本机浏览器（localStorage），不会上传，也不会和邮件、展会、电话会议、开发跟进四个模板库串值。换设备或清缓存后需重填。正式合同请按当地法律审阅后使用。',
        toolbar_key='contracts-tpl-vars', vars_=vars_, tpls=tpls,
        prev=('/contracts/terms', '30 条术语'), next_=('/contracts/phrases', '60 条句式库'))


# =====================================================================  句式
def build_phrases():
    groups = [
        ('quote', '报价与 PI · Quote & PI', [
            ('This quotation is valid until 30 April 2026 and is based on current raw-material prices.', '本报价有效期至 2026 年 4 月 30 日，基于当前原材料价格。', '中性'),
            ('USD 12.40 per piece, FOB Ningbo, Incoterms® 2020.', '每件 12.40 美元，FOB 宁波，Incoterms® 2020。', '中性'),
            ('Lead time: 35 days after receipt of the deposit and signed PI.', '交期：收到定金并签回 PI 后 35 天。', '中性'),
            ('Payment: 30% T/T deposit, 70% against copy of B/L.', '付款：30% 电汇定金，70% 见提单副本。', '中性'),
            ('This PI becomes binding once signed and the deposit is received.', '本 PI 于签回并收到定金后生效。', '偏正式'),
            ('Please sign and return the PI; we will issue the deposit invoice the same day.', '请签回 PI，我们当天开出定金发票。', '中性'),
            ('Our previous quotation expired on 30 April; the current price is USD 12.75 per piece.', '上一份报价 4 月 30 日到期，现价为每件 12.75 美元。', '中性'),
            ('I can hold this price until 30 May 2026.', '这个价格我可以保留到 2026 年 5 月 30 日。', '友好'),
            ('The price is firm for 30 days, after which it follows the chip price at the time of order.', '价格 30 天内固定，之后按下单时的芯片价格调整。', '中性'),
            ('MOQ is 500 pcs; the unit price is USD 11.60 for 1,000 pcs.', '起订量 500 件；1,000 件单价为 11.60 美元。', '中性'),
        ]),
        ('incoterms', 'Incoterms · 风险与费用', [
            ('Risk passes to the buyer when the goods are on board the vessel at Ningbo.', '风险在宁波装船时转移给买方。', '中性'),
            ('Under FOB, the buyer pays the ocean freight and insurance.', 'FOB 下海运费与保险由买方承担。', '中性'),
            ('Under CFR, we pay the freight, but risk passes at loading.', 'CFR 下我们付运费，但风险在装船时转移。', '中性'),
            ('Under CIF, we insure at 110% of the invoice value, ICC(C) minimum.', 'CIF 下我们按发票金额 110% 投保，最低 ICC(C) 险别。', '中性'),
            ('If you need all-risks cover, we can quote CIP instead.', '如果需要一切险，我们可以改报 CIP。', '中性'),
            ('Under DAP, we deliver to your warehouse; import clearance is on your side.', 'DAP 下我们送到贵司仓库，进口清关由贵方负责。', '中性'),
            ('We cannot clear customs in your country, so DDP is not workable for us.', '我们无法在贵国清关，DDP 对我们不可行。', '中性'),
            ('FOB applies to sea and inland waterway transport only.', 'FOB 只适用于海运和内河运输。', '偏正式'),
            ('For air freight, we suggest DAP London, Incoterms® 2020.', '空运建议用 DAP 伦敦，Incoterms® 2020。', '中性'),
            ('Please note the term must be followed by the named place.', '请注意术语后面必须写指定地点。', '偏正式'),
        ]),
        ('payment', '付款与信用证 · Payment', [
            ('The credit should be issued as an irrevocable L/C at sight.', '信用证应为不可撤销即期信用证。', '偏正式'),
            ('Please make the credit available for negotiation in China.', '请将信用证交单地设在中国议付。', '中性'),
            ('The expiry date should be 15 days after the latest shipment date.', '到期日应为最迟装运期后 15 天。', '中性'),
            ('We would need the inspection certificate issued by an independent inspection company.', '检验证书需由独立检验机构出具。', '中性'),
            ('We note the draft requires a certificate to be signed by the applicant.', '我们注意到证稿要求证书由开证申请人签署。', '中性'),
            ('Could you please amend the credit accordingly?', '能否请相应修改信用证？', '中性'),
            ('All banking charges outside China are for the applicant\'s account.', '中国境外银行费用由开证申请人承担。', '偏正式'),
            ('Payment shall be made to the account stated on the PI only.', '款项只能付至 PI 上载明的账户。', '偏正式'),
            ('We can accept 100% T/T 60 days after B/L date against credit insurance.', '在有信用保险的前提下，我们接受提单日后 60 天电汇。', '中性'),
            ('D/P at sight would be acceptable for the first order.', '首单可以接受即期付款交单。', '中性'),
        ]),
        ('inspection', '检验与索赔 · Inspection & Claims', [
            ('AQL 0 critical, 2.5 major, 4.0 minor per ISO 2859-1, level II.', '按 ISO 2859-1 二级水平，AQL 致命 0、主要 2.5、轻微 4.0。', '中性'),
            ('Pre-shipment inspection will be at the seller\'s factory before loading.', '出货前检验在卖方工厂装运前进行。', '中性'),
            ('The inspection may be carried out by an independent company such as SGS.', '检验可由 SGS 等独立机构进行。', '中性'),
            ('Any claim must be notified in writing within 15 calendar days after arrival at the destination port.', '任何索赔须在货到目的港后 15 个日历天内书面提出。', '偏正式'),
            ('Claims must be supported by photos and a survey report.', '索赔须附照片与检验报告。', '中性'),
            ('We confirmed that part of the shipment does not meet the agreed specification.', '我们确认部分货物不符合约定规格。', '中性'),
            ('We can replace the affected units free of charge in your next shipment.', '我们可在下批货中免费更换有问题的产品。', '中性'),
            ('Alternatively, we can issue a credit note for the affected lot.', '或者，我们可以就有问题的批次开具贷记单折价。', '中性'),
            ('Our liability for any claim is limited to the value of the affected lot.', '我们对任何索赔的责任以有问题批次的货值为限。', '偏正式'),
            ('Please tell us which option you prefer.', '请告知您更倾向哪个方案。', '友好'),
        ]),
        ('delivery', '交期与违约 · Delivery & Liability', [
            ('Lead time is 35 calendar days after receipt of the deposit and signed PI.', '交期为收到定金并签回 PI 后 35 个日历天。', '中性'),
            ('Lead time excludes the Chinese New Year holiday (8–20 February 2026).', '交期不含春节假期（2026 年 2 月 8–20 日）。', '中性'),
            ('Delays caused by late confirmation or late payment will extend the lead time accordingly.', '因确认迟延或付款迟延导致的延误将相应顺延交期。', '偏正式'),
            ('If we foresee a delay, we will notify you within 48 hours, with the reason and a revised date.', '如预计迟延，我们将在 48 小时内通知贵方，说明原因并给出新日期。', '中性'),
            ('Liquidated damages: 0.3% of the delayed goods per week, capped at 5%.', '违约金：迟延货物货值每周 0.3%，上限 5%。', '偏正式'),
            ('If the delay exceeds 6 weeks, the buyer may cancel the delayed portion.', '如迟延超过 6 周，买方可取消迟延部分。', '偏正式'),
            ('We can ship the first 500 pcs on the original date and the balance on 27 May.', '我们可在原定日期先发 500 件，余下 5 月 27 日发出。', '中性'),
            ('The event of force majeure must be notified within 15 days with reasonable evidence.', '不可抗力事件须在 15 天内通知并提供合理证明。', '偏正式'),
            ('If the event continues beyond 60 days, either party may terminate the affected order.', '如事件持续超过 60 天，任意一方可解除受影响订单。', '偏正式'),
            ('This contract is governed by the laws of the People\'s Republic of China.', '本合同适用中华人民共和国法律。', '偏正式'),
        ]),
        ('wording', '合同措辞 · Contract Wording', [
            ('The seller shall deliver the goods within 35 days after receipt of the deposit.', '卖方应于收到定金后 35 天内交货。', '偏正式'),
            ('The buyer shall pay the balance against copy of B/L.', '买方应凭提单副本支付尾款。', '偏正式'),
            ('The buyer may cancel the delayed portion after 6 weeks.', '买方可于 6 周后取消迟延部分。', '偏正式'),
            ('No variation shall be effective unless made in writing and confirmed by both parties.', '任何变更须以书面作出并经双方确认方生效。', '偏正式'),
            ('We can accept this clause if the liability is capped at 5% of the contract value.', '如果将责任上限设为合同金额的 5%，我们可接受此条款。', '中性'),
            ('Could we replace the inspection clause with the version below?', '能否将检验条款替换为以下版本？', '中性'),
            ('We propose the following wording: “Any claim must be notified in writing within 15 days…”', '我方建议措辞如下：「任何索赔须在 15 天内书面提出……」', '偏正式'),
            ('This email confirms our agreement today to revise the delivery date to 27 May 2026.', '本邮件确认今日商定将交期改为 2026 年 5 月 27 日。', '中性'),
            ('All other terms of PI-2026-0418 remain unchanged.', 'PI-2026-0418 的其他条款均不变。', '偏正式'),
            ('If this matches your understanding, please reply “Confirmed”.', '如与您的理解一致，请回复「Confirmed」。', '友好'),
        ]),
    ]
    n = sum(len(g[2]) for g in groups)
    assert n == 60, n
    T.phrases_page(CFG, 'phrases',
        title='合同与条款句式库 · 外贸英语学习站',
        desc='60 条合同与条款短句：报价与 PI、Incoterms、付款与信用证、检验与索赔、交期与违约、合同措辞六组，中英对照并标语气。',
        eyebrow='合同条款句式库 · 60 条',
        h1='60 条条款短句，按一笔订单的流程分类',
        lead='按签约与履约的流程分：报价与 PI → Incoterms → 付款与信用证 → 检验与索赔 → 交期与违约 → 合同措辞。',
        placeholder='搜索英文或中文，例如：FOB、索赔、notify、shall…',
        groups=groups, prefix='k',
        prev=('/contracts/templates', '8 份模板库'), next_=('/contracts/checklist', '12 项检查清单'))


# =====================================================================  清单
def build_checklist():
    toc = [('check', '12 项清单'), ('incos', 'Incoterms 速查'), ('pits', '五个条款坑')]
    groups = [
        ('报价与 PI · 4 项', [
            ('k1', '报价单 12 字段齐全：产品、规格、数量/MOQ、单价、币种、术语与地点、交期、付款、有效期、包装、检验、联系人', '每个数字都有单位；术语写全「术语 + 地点 + Incoterms® 2020」'),
            ('k2', '有效期与价格基础写明：到期日 + 汇率/原材料假设', '价格不是管一辈子；到期提醒 + 锁价窗口是给自己留的退路'),
            ('k3', 'PI 把条款锁死，并要求客户签回', '客户口头同意后补一封「确认三件事，请回 Confirmed」'),
            ('k4', '交期起算点写清：收到定金且签回 PI 后 N 天，节假日另写', '不写 ASAP、不写「尽快」'),
        ]),
        ('付款与检验 · 4 项', [
            ('k5', '付款方式写了百分比与节点：T/T 30/70 见提单副本 / L/C 即期 / D/P / O/A，并写明银行费用归属', '尾款节点用提单副本或提单日锚定，不写「到货后」'),
            ('k6', 'L/C 开证前核过五要点：类型、金额与公差、最迟装运、有效期与交单地、费用；软条款能改就改', '开证前发要点清单，比开出后改证省时省钱'),
            ('k7', '质量写成可检验的：抽样标准（ISO 2859-1 / 检验水平）、缺陷分级与 AQL 值、检验项目', 'AQL 0 致命 / 2.5 主要 / 4.0 轻微，附检验条件'),
            ('k8', '检验方式与费用归属写明：出货前 / 第三方 / 装运港 / 目的港，谁出钱', '客户来验厂提前 5 个工作日约'),
        ]),
        ('索赔与履约 · 4 项', [
            ('k9', '索赔期用日历天并写起算点：到目的港后 15 天，附照片与检验报告', '不写「尽快 / 合理期限 / 到货后随时」'),
            ('k10', '补救方案写过三种：补货 / 折价（贷记单）/ 退货，并写明责任以该批次货值为限', '异议信先确认事实，再给两个可选方案'),
            ('k11', '迟延与不可抗力条款齐：48 小时通知、违约金比例与上限、不可抗力通知 + 证明 + 持续后果', '违约金有上限；不可抗力不含原材料涨价与迟延付款'),
            ('k12', '适用法与争议解决写清一个：仲裁机构与规则或管辖法院；中英文本不一致以哪种为准', '变更必须书面确认：No variation unless in writing'),
        ]),
    ]
    incos = table(['术语', '风险转移', '主运费', '保险', '进口清关'], [
        ['<b>EXW</b>', '卖方场所交货', '买方', '买方', '买方'],
        ['<b>FOB</b>', '装船时', '买方', '买方', '买方'],
        ['<b>CFR</b>', '装船时', '卖方', '买方', '买方'],
        ['<b>CIF</b>', '装船时', '卖方', '卖方（ICC(C) 最低）', '买方'],
        ['<b>DAP</b>', '目的地待卸货', '卖方', '卖方', '买方'],
        ['<b>DDP</b>', '目的地已清关', '卖方', '卖方', '卖方'],
    ])
    pits = steps([
        ('FOB 后面没写港口', '只有 <span class="en">FOB</span>，不知道装运港在哪；争议时连适用单价都说不清。写成 <span class="en">FOB Ningbo, Incoterms® 2020</span>。'),
        ('付款节点写成「到货后」', '船期、清关、仓库签收各有各的解释；用 <span class="en">against copy of B/L</span> 或 <span class="en">after B/L date</span> 锚定。'),
        ('索赔期没有起算点，写「尽快」', '没有天数与起算日，索赔期等于无限长，或被对方一句「过期了」挡回。'),
        ('违约金没有上限', '按天累加却无上限，客户一算账就不敢签；写清费率、基数与上限（常见 3%–10%）。'),
        ('L/C 软条款：由申请人出证或会签', '付款的开关握在对方手里。开证前就要求改为独立检验机构出证，或写明「effective upon issue」。'),
    ])
    after = [h2('incos', '02', 'Incoterms 速查：五问一表') + incos,
             h2('pits', '03', '五个最常见的条款坑') + pits]
    T.checklist_page(CFG, 'checklist',
        title='合同与条款检查清单 · 外贸英语学习站',
        desc='合同与条款 12 项检查清单：报价与 PI 4 项、付款与检验 4 项、索赔与履约 4 项；附 Incoterms 速查表与五个最常见条款坑。勾选状态独立记在本机浏览器。',
        eyebrow='报价前 · 签约前 · 履约中',
        h1='合同与条款检查清单',
        toc=toc, key='contracts-check', done_msg='条款可以发出去了',
        lead='合同纠纷的种子，多半在报价、PI 和条款来回的那几封邮件里就种下了：<strong>术语没写地点、付款没写节点、索赔没写起算日、违约金没有上限</strong>。<br />这张清单分报价与 PI、付款与检验、索赔与履约三段共 12 项，勾选状态只存在本机浏览器，与邮件、展会、电话会议、开发跟进四份清单分开记。',
        intro_title='报价与 PI / 付款与检验 / 索赔与履约 12 项', groups=groups, after=after,
        prev=('/contracts/phrases', '60 条句式库'), next_=('/contracts/quiz', '10 题自测'))


# =====================================================================  自测
def build_quiz():
    qs = [
        ('Incoterms · 写法', '下面哪个 Incoterms 写法最完整、最稳妥？', [
            ('FOB', False),
            ('FOB Ningbo, Incoterms® 2020', True),
            ('FOB China', False),
            ('FOB price', False),
        ], 'Incoterms 必须写全三件：<strong>术语 + 具体地点 + 版本</strong>。只写 FOB 或写 China 都不算交货地点。'),
        ('Incoterms · 风险转移', '客户问 <span class="en">Under CIF Hamburg, when does the risk pass to us?</span> 正确答案是？', [
            ('When the goods arrive at Hamburg port.', False),
            ('When the goods are loaded on board at the port of shipment.', True),
            ('When the buyer pays the invoice.', False),
            ('When the cargo is insured.', False),
        ], 'CIF 与 FOB、CFR 一样，风险在<strong>装运港装船时</strong>转移；只是卖方多付了海运费和保险费。'),
        ('Incoterms · 误用', '客户要求空运，同事在报价里写了 <span class="en">FOB Shanghai</span>。问题在哪？', [
            ('没问题，FOB 什么运输都能用。', False),
            ('FOB 只适用于海运和内河运输；空运应改用 DAP / FCA 等。', True),
            ('应该写成 FOB Airport。', False),
            ('空运必须用 DDP。', False),
        ], '<strong>FOB 仅适用于海运或内河运输</strong>。空运没有「装船」这个节点，应改用 FCA、DAP 或 DDP。'),
        ('付款 · T/T 节点', '下面哪句付款条款最不容易起争议？', [
            ('30% deposit, balance after delivery.', False),
            ('30% T/T deposit; 70% against copy of B/L.', True),
            ('30% deposit, balance when you receive the goods.', False),
            ('30% deposit, rest later.', False),
        ], '尾款节点要锚定单证日期：<strong>against copy of B/L</strong>（见提单副本）或 after B/L date。「到货后」有船期与清关的变数。'),
        ('付款 · L/C 软条款', '信用证草稿里写「inspection certificate to be issued and signed by the applicant」。最合适的反应是？', [
            ('没问题，反正是客户开的证。', False),
            ('要求改为由独立检验机构（如 SGS）出具证书。', True),
            ('要求把证书改成自己写。', False),
            ('不管它，单据照交。', False),
        ], '由开证申请人出证或会签是典型<strong>软条款</strong>——付款开关握在对方手里。开证前就提出改用独立检验机构出证。'),
        ('检验 · AQL', '合同约定 <span class="en">AQL 2.5 major / 4.0 minor per ISO 2859-1</span>。它是什么意思？', [
            ('主要缺陷不超过 2.5%，轻微缺陷不超过 4.0%。', False),
            ('按 ISO 2859-1 抽样，主要缺陷的 AQL 为 2.5、轻微为 4.0，抽检结果在限内即接收该批。', True),
            ('每 100 件允许 2.5 件主要缺陷，且全检。', False),
            ('只要是 ISO 标准就自动适用，不用写数字。', False),
        ], 'AQL 是<strong>抽样验收的质量水平</strong>，配合抽样标准与检验水平使用；写清缺陷分级、AQL 值与检验项目才可执行。'),
        ('索赔期', '下面哪句索赔期条款最清楚？', [
            ('Claims: as soon as possible.', False),
            ('Claims: within 15 calendar days after arrival at the destination port, with photos and a survey report.', True),
            ('Claims: within a reasonable time after delivery.', False),
            ('Claims: no claim after shipment.', False),
        ], '索赔期必须可计算：<strong>日历天数 + 起算日 + 证据要求</strong>。「合理期限」「尽快」都无法执行。'),
        ('交期与违约', '交期 35 天，怎么写才清楚？', [
            ('Delivery: 35 days.', False),
            ('Lead time: 35 calendar days after receipt of the 30% deposit and signed PI.', True),
            ('Delivery: ASAP after payment.', False),
            ('Delivery: 35 working days (seller or buyer days not specified).', False),
        ], '交期要写<strong>起算点、日历天/工作日、节假日安排</strong>；只写 35 天，客户从下单日算、你从收款日算，必然扯皮。'),
        ('不可抗力', '下面哪项通常<strong>不</strong>构成不可抗力？', [
            ('政府 suddenly 禁止出口该类产品', False),
            ('台风导致港口停运两周', False),
            ('供应商的芯片涨价了，成本太高', True),
            ('疫情导致工厂停工，政府要求隔离', False),
        ], '<strong>市场价格波动、原材料涨价、自身供应商违约</strong>通常不构成不可抗力；不可抗力是「不能预见、不能避免、不能克服」的外部事件，还须及时通知并提供证明。'),
        ('合同措辞', '合同条款里想表达「卖方有义务在 35 天内交货」，用哪个词？', [
            ('The seller should deliver within 35 days.', False),
            ('The seller shall deliver within 35 days.', True),
            ('The seller may deliver within 35 days.', False),
            ('The seller will try to deliver within 35 days.', False),
        ], '<strong>shall</strong> 是合同义务；<span class="en">should</span> 是建议、<span class="en">may</span> 是权利、<span class="en">try</span> 不是承诺。'),
    ]
    T.quiz_page(CFG, 'quiz',
        title='合同与条款情景自测 · 外贸英语学习站',
        desc='10 道合同与条款情景单选题：Incoterms 写法与风险转移、空运误用、T/T 节点、L/C 软条款、AQL、索赔期、交期、不可抗力与 shall/may，选完立刻判定并给解析。',
        eyebrow='合同条款情景自测 · 10 题',
        h1='十个条款瞬间，看看你会怎么写',
        lead='每题一个真实场景——术语怎么写、付款节点怎么定、索赔期怎么起算、L/C 草稿哪句要改。选完立刻判定并给解析。错的题比对题有用：那就是你下一份 PI 里会埋的坑。',
        questions=qs,
        msgs=('全对。术语写法、付款节点、索赔与违约已经可以独立审一份 PI 了。', '基本过关，把错题的说明再看一遍，尤其是 Incoterms 与索赔期那两题。', '建议回到「Incoterms 2020」「付款条款」两页再过一轮，再回来做一次。'),
        prev=('/contracts/checklist', '12 项检查清单'), next_=('/contracts/', '← 主题首页'))


if __name__ == '__main__':
    build_home()
    build_quote()
    build_incoterms()
    build_payment()
    build_inspection()
    build_delivery()
    build_wording()
    build_terms()
    build_templates()
    build_phrases()
    build_checklist()
    build_quiz()
    print('contracts built: 12 pages')
