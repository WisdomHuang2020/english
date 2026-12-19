# -*- coding: utf-8 -*-
"""Topic 04 客户开发与跟进（/outreach/）：11 页。
运行：python tools/build_outreach.py
"""
import topiclib as T
from topiclib import h2, p, en, table, steps, mail, callout, cards, pager

CFG = dict(
    key='outreach', dir='outreach', home='/outreach/',
    brand_sub='外贸英语 · 客户开发',
    nav=[
        ('/', '首页'), ('/outreach/', '开发跟进'), ('/outreach/templates', '模板库'),
        ('/outreach/phrases', '句式库'), ('/email/', '邮件英语'), ('/calls/', '电话会议'),
        ('/expo/', '展会英语'), ('/outreach/checklist', '检查清单'), ('/outreach/quiz', '自测'),
    ],
    foot_desc='外贸英语学习站。主题一《邮件英语》管写，主题二《展会与客户拜访》管面对面，主题三《电话与视频会议》管实时，主题四《客户开发与跟进》管陌生客户的第一封信与之后的每一次跟进：把客户画像、三行开发信、3/7/14/30 跟进、沉默唤醒、被拒留门与转介绍拆成能直接改的结构、模板和清单。',
    foot_nav=[
        ('/', '首页'), ('/outreach/', '客户开发与跟进'), ('/outreach/who', '写给谁'),
        ('/outreach/first', '第一封开发信'), ('/outreach/followup', '跟进节奏'),
        ('/outreach/wake', '沉默唤醒'), ('/outreach/keepdoor', '被拒留门'),
        ('/outreach/repeat', '转介绍与复购'), ('/outreach/templates', '模板库'),
        ('/outreach/phrases', '句式库'), ('/outreach/checklist', '检查清单'),
        ('/outreach/quiz', '自测'), ('/email/', '邮件英语'), ('/calls/', '电话会议'),
        ('/expo/', '展会英语'), ('/glossary/', '行业词汇'), ('/outreach/#faq', '常见问题'),
    ],
    foot_notes=[
        '内容基础：商务邮件与口语参考《英文商务邮件必备表达》《商务英语口语王》《商务英语实战精选》《Talk English》；商务书面与礼节参考《Guide to Good Business Communications》。例句中的公司、人名、邮箱、价格与单号均为虚构，仅作写法演示。',
        '合规提示：开发信须遵守收件人所在地的反垃圾邮件与数据保护规则（如美国 CAN-SPAM、欧盟 GDPR 与 ePrivacy）：只联系与业务相关的收件人、写明真实身份与退订方式、不使用来源不明的名单、不伪造回复链。站内内容为写作参考，不构成法律意见。',
    ],
)


def errs(id_, num, title, rows):
    return h2(id_, num, title) + table(['别写 / 别说', '改成', '为什么'], rows)


def b(s):
    return '<span class="bad">%s</span>' % s


def g(s):
    return '<span class="good">%s</span>' % s


# =====================================================================  首页
def build_home():
    principles = cards([
        (None, 'Principle 01', '先研究，再开口',
         '发出前花 10 分钟看对方官网、展会名录、招聘和社媒。一句<strong>只对他成立</strong>的开场（你们在扩门店 / 你们新上了户外线），比十句公司介绍管用。', None),
        (None, 'Principle 02', '三行法则',
         '第一封只说三件事：为什么是你、能帮他解决什么、回一句要花多久。不写公司历史，不塞产品目录，<strong>只换一个回复</strong>。', None),
        (None, 'Principle 03', '跟进带新信息',
         '不写 <span class="en">just following up</span>。每次跟进带一点新东西——新案例、样品、价格有效期、行业消息——给对方一个<strong>现在回你</strong>的理由。', None),
    ], 3)

    five = steps([
        ('画像与切入', '先定「写给谁」：对方卖什么、从哪进货、最近发生了什么。找一个只对他成立的角度：价格、交期、新品、合规。'),
        ('第一封', '主题行说清产品与对方；正文三行：为什么是你 → 能解决什么 → 低门槛问题（<span class="en">Worth a quick look?</span>）。'),
        ('跟进 D3 / D7 / D14', '每次只做一件事：补案例、给样品方案、抛一个二选一问题。<span class="en">Useful if you\'re reviewing suppliers</span> 这类软钩子比「请回复」有效。'),
        ('沉默唤醒', '三次没回就换一扇门：换角度、换联系人、换渠道（WhatsApp / LinkedIn / 电话），或发一封体面的告别信。'),
        ('被拒后留门与转介绍', '「不是现在 / 太贵 / 已有供应商」都有固定接法；交付顺利时再要一次转介绍，把一次成交变成一串。'),
    ])

    mods = cards([
        ('/outreach/who', 'Module 01', '写给谁：画像与切入', '客户画像三件事、10 分钟研究清单、四个切入角度、找对人（采购/产品/老板）。', '<span class="badge badge--live">10 分钟</span>'),
        ('/outreach/first', 'Module 02', '第一封开发信', '三行法则、主题行六个公式、一封 110 词范文、附件与合规底线。', '<span class="badge badge--live">12 分钟</span>'),
        ('/outreach/followup', 'Module 03', '跟进节奏 3/7/14/30', '每次带新信息、14 天序列示例、不写 just following up 的替代句。', '<span class="badge badge--live">12 分钟</span>'),
        ('/outreach/wake', 'Module 04', '沉默客户唤醒', '换角度 / 换联系人 / 换渠道 / 告别式邮件，四扇门什么时候开。', '<span class="badge badge--live">10 分钟</span>'),
        ('/outreach/keepdoor', 'Module 05', '被拒后留门', '「不是现在 / 价格太高 / 已有供应商」三种回应的固定接法。', '<span class="badge badge--live">10 分钟</span>'),
        ('/outreach/repeat', 'Module 06', '转介绍与复购', '转介绍请求的时机与说法、节日问候的分寸、新品推荐与老客户唤醒。', '<span class="badge badge--live">10 分钟</span>'),
    ], 3)

    rhythm = table(['天', '这封信只做一件事', '写什么', '长度'], [
        ['<b>D0</b>', '拿到一次回复', '三行：为什么是你 / 能解决什么 / 低门槛问题', '90–130 词'],
        ['<b>D3</b>', '补一条对他有用的新信息', '一个案例、一张图、一份规格对照；<span class="en">One quick update…</span>', '3–4 行'],
        ['<b>D7</b>', '换角度', '样品方案 / 交期 / 认证 / 他同行或同类客户的做法', '4–5 行'],
        ['<b>D14</b>', '只要一个字', '二选一：<span class="en">Should I send the sample, or hold off for next quarter?</span>', '2–3 行'],
        ['<b>D30</b>', '体面收尾、留门', '告别信：不追了，门开着；给一个下次联系的时间', '3 行'],
    ])

    faq = cards([
        (None, 'FAQ', '开发信到底多长？',
         '90–130 词，手机上五屏以内。对方在电梯里能读完、站着能回一句，就是合格长度。附件首封不超过一页。', None),
        (None, 'FAQ', '对方不回，是不是英文不好？',
         '九成不是。不回的原因通常是：没看出跟他有关、没看出能解决什么、或者不需要回。三行法则是对这三点的直接修补。', None),
        (None, 'FAQ', '一天发多少封合适？',
         '质量优先于数量。 personally addressed 的 20–30 封（每封都研究过）比群发 500 封回复率高。同一家公司同一时间只发一个联系人。', None),
        (None, 'FAQ', '只找到 info@ 邮箱怎么办？',
         '照样能写，但第一行请对方转交：<span class="en">Could you pass this to whoever handles lighting sourcing?</span> 同时去 LinkedIn 找职位名称，尽量补一个真名。', None),
        (None, 'FAQ', '跟了几次没回，还要跟吗？',
         '按 3/7/14/30 走完一轮，30 天发告别信；之后每季度一条真正有用的信息（新产品、价格窗口、行业标准变化）即可，不要每周骚扰。', None),
        (None, 'FAQ', '可以群发吗？可以买名单吗？',
         '可以批量，但不能群发——每封至少有对方公司名和一个只对他成立的点。不买来源不明的名单：合规风险高、退信率高、还伤发件域名信誉。', None),
    ], 2)

    main = """  <section class="hero">
    <div class="shell">
      <p class="eyebrow">主题四 · 客户开发与跟进</p>
      <h1>第一封开发信，<br /><em>不卖产品</em>，只换一个回复</h1>
      <p class="lead">
        开发信没人回，多半不是英文不好，而是三件事没说清：<strong>为什么是你、能解决什么、回一句要多久</strong>。
        这个主题从「写给谁」开始，拆第一封的三行法则、3/7/14/30 跟进、沉默唤醒、被拒留门与转介绍——
        六个模块，每个都配能直接改的句子。一次成交好不好说，能不能让陌生客户开口，练得出来。
      </p>
      <div class="hero-actions">
        <a class="btn" href="/outreach/who">从「写给谁」开始 →</a>
        <a class="btn btn--ghost" href="/outreach/phrases">先看 70 条开发跟进句式</a>
      </div>
      <div class="stats">
        <div class="stat"><b>6</b><span>模块</span></div>
        <div class="stat"><b>12</b><span>模板</span></div>
        <div class="stat"><b>70</b><span>句式</span></div>
        <div class="stat"><b>8</b><span>情景自测</span></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>三条开发原则</h2>
        <span class="hint">陌生客户打开一封邮件只有三秒；你只能靠这三件事留住他</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>从陌生到回复的五步</h2>
        <span class="hint">每一步只完成一个动作，不要跳过</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>六个模块</h2>
        <span class="hint">按「发出第一封 → 跟进 → 唤醒 → 留门 → 复购」的顺序排</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>跟进节奏总表：D0 → D30</h2>
        <span class="hint">每一封都要回答「这对收件人有什么用」</span>
      </div>
      %s
      <div class="callout callout--tip">
        <span class="co-title">一句提醒</span>
        跟进不是在日历上打勾，而是每次把「我能帮他的一件事」再说短一点。D14 那封只有两个选项的问题，常常是整条序列里回复率最高的一封。
      </div>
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
        建议按 01 → 06 的顺序看。每个模块读完，去 <a href="/outreach/templates">模板库</a> 找对应那封改成自己的产品，再把
        <a href="/outreach/phrases">70 条句式</a> 过两遍；发出第一封前用 <a href="/outreach/checklist">10 项清单</a> 逐项打勾，
        最后做 <a href="/outreach/quiz">8 题情景自测</a>。
      </div>
    </div>
  </section>
""" % (principles, five, mods, rhythm, faq)
    T.write('outreach/index', T.doc(CFG, '/outreach/', '客户开发与跟进 · 外贸英语学习站',
        '外贸英语主题四：客户画像与切入角度、三行法则第一封开发信、3/7/14/30 跟进节奏、沉默客户唤醒、被拒后留门、转介绍与复购；六个模块、12 份模板、70 条句式、10 项清单与 8 题自测。', main))


# =====================================================================  M1 写给谁
def build_who():
    toc = [('who', '客户画像'), ('research', '10 分钟研究'), ('angle', '四个切入角度'),
           ('titles', '找对人'), ('errors', '中式纠错'), ('before', '写之前 3 件')]
    secs = []
    secs.append(h2('who', '01', '先画客户画像：只问三件事') + p('画像不是把对方公司历史抄一遍，而是回答三个会直接影响你怎么写的问题：他们卖什么、卖给谁、现在从哪进货。答案决定你的开场能不能「只对他成立」。') + table(
        ['问题', '看什么', '怎么影响第一句'], [
            ['<b>卖什么</b>', '产品线里有没有你做的品类；是成品、配件还是方案', '做同类就说配套或替代；没有就说品类缺口'],
            ['<b>卖给谁</b>', '零售、批发、工程、电商；面向的价位带', '价位带决定你先讲价格、交期还是合规'],
            ['<b>从哪进货</b>', '品牌方、进口商、本地工厂、中国供应商', '已有进口就谈「第二供应商」，本地制造就谈成本差'],
        ]))
    secs.append(h2('research', '02', '10 分钟研究：去哪看、找什么') + p('不需要长篇商业分析。按下面四个来源各看两分钟，每条只记一句「可用的切入点」。') + table(
        ['来源', '看什么', '可以写成第一句'], [
            ['<b>官网</b>', '首页主推产品、关于我们、新闻、招聘', '<span class="en">I saw your new outdoor range on the site.</span>'],
            ['<b>展会名录</b>', '近两年是否参展、展位、展品类别', '<span class="en">You exhibited at Light+Building — we were there too.</span>'],
            ['<b>社媒 / LinkedIn</b>', '公司动态、新开店、扩仓、招聘采购', '<span class="en">Congratulations on the new warehouse in Leeds.</span>'],
            ['<b>招投标 / 公告</b>', '政府与地产项目、新品认证', '<span class="en">I noticed you won the municipal retrofit tender.</span>'],
        ]) + callout('tip', '「10 分钟」怎么算', '官网 3 分钟（首页 + 关于 + 产品）→ 社媒 3 分钟（最近 3 条动态）→ 招聘/公告 2 分钟 → 写一句切入点。找不到任何一条时，就把切入点放在品类和对方市场，不要硬编。'))
    secs.append(h2('angle', '03', '四个切入角度：挑一个用，别全塞') + table(
        ['角度', '什么时候用（信号）', '第一句示例'], [
            ['<b>价格 / 成本</b>', '对方是进口商或零售商，现有进货价偏高或客流敏感', '<span class="en">A retailer in Lyon cut unit cost by 12% by switching to this panel.</span>'],
            ['<b>交期 / 备选供应</b>', '行业缺货、旺季、对方在扩产或扩店', '<span class="en">If your current lead time is 45 days, we can hold 30 days on 500 pieces.</span>'],
            ['<b>新品 / 缺口</b>', '对方产品线里没有你这个品类，或刚进新市场', '<span class="en">You cover the indoor range but not the 36W panel — that is where we focus.</span>'],
            ['<b>认证 / 合规</b>', '对方新进欧盟或北美市场、有采购标准', '<span class="en">Our panels carry CE and RoHS with reports you can pass to your buyers.</span>'],
        ]) + p('四个角度一次只用<strong>一个</strong>。都写上去，对方反而看不出重点；剩下的留在跟进信里，一封信一个新信息，正好用完 D3 / D7 / D14。'))
    secs.append(h2('titles', '04', '找对人：岗位、角色与开场侧重') + p('同一个公司，发给采购、产品经理和老板，开场完全不同。找不到具体人时，用岗位名比用 <span class="en">Dear Sir or Madam</span> 好得多。') + table(
        ['角色', '最关心', '开场侧重'], [
            ['<b>采购 / 买手</b>', '价格、条款、交期、供应稳定', '报价结构与 MOQ，不夸技术'],
            ['<b>产品 / 工程</b>', '规格、参数、认证、匹配度', '给数据表与可比参数'],
            ['<b>老板 / 总经理</b>', '利润、新机会、风险', '一两句结果（省多少、卖多快）'],
            ['<b>店长 / 市场</b>', '上手难度、陈列、包装', '样品和小订单门槛'],
        ]) + callout('', '决策链一句话', '一个单子通常有四类人：<b>发起者</b>（觉得可以看看）、<b>影响者</b>（工程/产品）、<b>拍板者</b>（老板/采购负责人）、<b>把关者</b>（质检/财务）。开发信只要先打动发起者，再问他「还应该和谁一起看」——<span class="en">Would it help if I sent this to your purchasing team too?</span>'))
    secs.append(errs('errors', '05', '中式纠错：画像与称呼', [
        [b('Dear Sir or Madam, / To Whom It May Concern'), g('Hi Anna,'), '拼出真名就写名；<span class="en">To Whom It May Concern</span> 像群发'],
        [b('We are a leading manufacturer with 20 years of experience.'), g('I noticed you have just added 20 stores in northern Italy.'), '对方不关心你多大，关心你和他有什么关系'],
        [b('I got your email from the internet.'), g('I came across your outdoor lighting range on your website.'), '说来源要具体，让对方知道你为什么找到他'],
    ]))
    secs.append(h2('before', '06', '写之前 3 件事') + steps([
        ('核一遍邮箱', '用邮箱验证工具查一次；<span class="en">info@</span> 也行但要请对方转交。收到退信就停止，不反复发同一地址。'),
        ('定一个联系人', '同一家公司一轮只写一个人；抄送越少越好，别把两个采购放同一封里。'),
        ('写一句测试句', '用一句话回答「他为什么今天要回我」。写不出来，说明前面三步还没做够。'),
    ]))
    T.module_page(CFG, 'who', title='写给谁：客户画像与切入角度 · 外贸英语学习站',
        desc='客户画像三件事、10 分钟研究清单、四个切入角度、按岗位与角色找对人，附中式纠错与写之前 3 件事。',
        eyebrow='模块 01 · 客户开发与跟进', h1='写给谁', toc=toc, secs=secs,
        lead='开发信的第一稿不是写，是<strong>看</strong>。花 10 分钟弄清：对方卖什么、卖给谁、现在从哪进货，再找一个只对他成立的角度。看完再写，你的第一句才不会像群发。',
        prev=('/outreach/', '主题首页'), next_=('/outreach/first', '第一封开发信'))


# =====================================================================  M2 第一封
def build_first():
    toc = [('three', '三行法则'), ('subject', '主题行'), ('full', '完整示例'), ('attach', '附件与合规'), ('errors', '中式纠错'), ('sent', '发出去前 5 件')]
    secs = []
    secs.append(h2('three', '01', '三行法则：只写三件事') + p('一封开发信能装下的只有三件事。每件一到两句，顺序不要改。') + table(
        ['行', '回答对方什么问题', '句式'], [
            ['<b>第一行 · 为什么是你</b>', '我为什么要读这封信（关联点）', '你看到了他的什么：产品线、新店、展会、招聘、公告'],
            ['<b>第二行 · 能解决什么</b>', '对我有什么好处（结果，不是参数）', '同行的具体结果：省多少、快几天、通过哪项认证；一个就够'],
            ['<b>第三行 · 低门槛请求</b>', '回你要花多久（问一个问题，不是让你做决定）', '<span class="en">Worth a quick look at one spec sheet?</span> / <span class="en">Open to a 20-minute call?</span>'],
        ]) + callout('tip', '合格线', '把信里任何一句删掉，如果对方就不回了——那句必须留；删掉后不影响回不回，就删。通常删到最后剩下 3–5 句。'))
    secs.append(h2('subject', '02', '主题行：六个公式，写出产品 + 对方') + p('主题行只有一个任务：让对方知道<strong>这封信与他有关</strong>，而不是「又有人来推销」。短于 60 个字符，不用感叹号，不写 <span class="en">Re:</span>。') + table(
        ['公式', '示例'], [
            ['<b>产品 + 对方公司</b>', '<span class="en">36W panel for Weber Retail\'s outdoor range</span>'],
            ['<b>结果 / 数字</b>', '<span class="en">15% lower lighting cost for your retail stores</span>'],
            ['<b>触发事件</b>', '<span class="en">Following your new Leeds warehouse</span>'],
            ['<b>一个问题</b>', '<span class="en">Second supplier for your 36W panels?</span>'],
            ['<b>样品 / 小单</b>', '<span class="en">Sample of our 36W panel for testing?</span>'],
            ['<b>认证 / 合规</b>', '<span class="en">CE, RoHS and IES files for your 36W panels</span>'],
        ]) + table(['别用', '为什么'], [
            [b('Cooperation / Business proposal / Greetings from China'), '每个供应商都这么写，等于没写'],
            [b('RE: Your company'), '看不出卖什么；大写还像垃圾邮件'],
        ]))
    secs.append(h2('full', '03', '完整示例：一封 110 词的第一封开发信') + mail(
        [('From', 'Lin Tao &lt;lin.tao@brightline-lighting.example&gt;'), ('To', 'Anna Weber &lt;a.weber@weber-retail.example&gt;'), ('Subject', '36W panel for Weber Retail\'s outdoor range')],
        ['Hi Anna,',
         'I came across Weber Retail\'s new outdoor lighting range on your website — it covers the storefront fixtures well, but I noticed there is no 36W panel in the line.',
         'We make LED panels for two retail chains in Germany. Their lighting cost per store dropped about 15% after switching to our 36W model, and the 4000K version arrived in 28 days.',
         'Would it be useful if I sent a one-page spec sheet and our price for 500 pieces? It takes about 30 seconds to read.',
         'Best regards,<br />Lin Tao · Brightline Lighting'],
        '约 110 词，没有一句公司介绍。<b>第一行</b>是具体观察，<b>第二行</b>是同类客户的结果，<b>第三行</b>只问一件很小的事。签名按 <a href="/email/">邮件主题</a> 的格式带职位、公司与联系方式。') + mail(
        [('Subject', '唯一写 info@ 时的开头'), ('Body', '三句')],
        ['Hi,',
         'Could you pass this to whoever handles lighting sourcing? I could not find a name on the site.',
         'We supply 36W LED panels to retail chains in Europe — one chain cut lighting cost by about 15% after the switch. Our lead time is 28 days for 500 pieces, with CE and RoHS reports included.',
         'If whoever handles this would like a one-page spec sheet, a quick reply to this email is enough. Thank you for your help.'],
        '只找到公共邮箱时的写法：第一句就请对方转交并说明原因；正文仍然是三行法则，只是多了一句转交请求。'))
    secs.append(h2('attach', '04', '附件与合规底线') + table(
        ['项目', '做法', '不要做'], [
            ['<b>首封附件</b>', '不放附件；用一页链接或正文说「回复即发」', '不在首封放 10MB 的目录或压缩包'],
            ['<b>图片</b>', '一张小图或纯文字；<span class="en">tracking pixel</span> 能不用就不用', '不塞满截图和动图'],
            ['<b>退订</b>', '写一句 <span class="en">Not the right contact? Reply "remove" and I will not email again.</span>', '不写「回复 TD 退订」这类仅针对国内短信的做法'],
            ['<b>身份</b>', '真实姓名、公司、地址、电话；发件域名与官网一致', '不用 <span class="en">gmail</span> 随便新注册的号冒称公司邮箱'],
            ['<b>名单</b>', '只发与业务相关的公司邮箱；来源可说明', '不买来历不明的名单，不群发抄送'],
        ]) + callout('warn', '合规提醒', '美国 CAN-SPAM、欧盟 GDPR / ePrivacy 与英国 PECR 都对商业邮件有要求：真实主题、真实身份、说明联系依据、提供拒绝再次联系的方式。面向欧盟的 B2B 邮件也应限于与收件人职责相关的联系。站内内容不构成法律意见。'))
    secs.append(errs('errors', '05', '中式纠错：第一封', [
        [b('We are a leading manufacturer of LED lighting with 20 years of experience…'), g('We make 36W LED panels for retail chains in Europe.'), '两行以内说清「你做什么」；年限放签名或以后再说'],
        [b('Please find attached our catalog and price list.'), g('Would a one-page spec sheet be useful? I can send it right away.'), '首封不带大附件，改用「回复即发」的门槛式请求'],
        [b('Looking forward to your reply. / Waiting for your reply.'), g('Would 500 pieces at this price work for a trial order?'), '「期待回复」不构成理由；用一个具体的小问题替代'],
    ]))
    secs.append(h2('sent', '06', '发出去前 5 件事') + steps([
        ('换位读一遍', '把信读给自己：如果我是这位采购，今天为什么要回？答不上就改第一行。'),
        ('主题行去掉感叹号', '主题里不留 <span class="en">!</span> 和全大写；写清楚产品和对方公司名。'),
        ('检查姓名与公司', '对方姓名拼写、公司名大小写；<span class="en">Mr./Ms.</span> 用姓，不用名。'),
        ('定好退出方式', '退订句、真实签名都在；发件地址是能收回复的公司邮箱。'),
        ('记进追踪表', '一行：公司 / 联系人 / 发送日 / D3 / D7 / D14 / D30 下一次日期。'),
    ]))
    T.module_page(CFG, 'first', title='第一封开发信：三行法则与主题行 · 外贸英语学习站',
        desc='第一封开发信的三行法则（为什么是你 / 能解决什么 / 低门槛请求）、主题行六个公式、110 词范文、附件与合规底线、发出去前 5 件。',
        eyebrow='模块 02 · 客户开发与跟进', h1='第一封开发信', toc=toc, secs=secs,
        lead='第一封的目标不是成交，是<strong>换来一次回复</strong>。三行法则把「为什么是你、能解决什么、回一句要多久」说清楚；主题行让人愿意打开，低门槛问题让人愿意回。',
        prev=('/outreach/who', '写给谁'), next_=('/outreach/followup', '跟进节奏'))


# =====================================================================  M3 跟进节奏
def build_followup():
    toc = [('rhythm', '3/7/14/30'), ('newinfo', '带新信息'), ('fourteen', '14 天序列示例'), ('nosorry', '不写 just following up'), ('errors', '中式纠错'), ('track', '追踪表')]
    secs = []
    secs.append(h2('rhythm', '01', '3 / 7 / 14 / 30：每一封都有不同的任务') + p('跟进不是重复同一句话。四次跟进各做一件事，每一封都比上一封<strong>更短、更容易回</strong>。') + table(
        ['时间', '任务', '写什么', '长度'], [
            ['<b>D3</b> · 补一条价值', '证明「我不是群发」', '一个案例片段、一张规格对照、一句行业观察', '3–4 行'],
            ['<b>D7</b> · 换角度', '给他一个新的理由', '样品、交期承诺、认证、他同行或同市场客户的做法', '4–5 行'],
            ['<b>D14</b> · 只要一个字', '降低回复成本', '二选一问题；回 A 或 B 都算成功', '2–3 行'],
            ['<b>D30</b> · 体面告别', '留门', '不追了，门开着；给下一次的时间点', '3 行'],
        ]) + callout('tip', '间隔不要更密', '第一周内不要连发两封；同一联系人一轮最多四封。对方回了、哪怕只是「not now」，就停止序列，进入 <a href="/outreach/keepdoor">模块 05 被拒留门</a>。'))
    secs.append(h2('newinfo', '02', '每次带新信息：五种「新东西」') + p('跟进信里至少要有一样上一封没出现过的内容。只有「再次联系」的跟进，本质是催。') + table(
        ['新信息', '一句话怎么写'], [
            ['<b>案例 / 结果</b>', '<span class="en">One of our EU chains moved to this panel and cut lighting cost about 15%.</span>'],
            ['<b>样品方案</b>', '<span class="en">We can send two samples by DHL this week, free of charge.</span>'],
            ['<b>价格 / 有效期</b>', '<span class="en">The 36W price holds until 30 April, then the chip price increase kicks in.</span>'],
            ['<b>认证 / 报告</b>', '<span class="en">Our CE and RoHS test reports are back — I can send the PDF.</span>'],
            ['<b>行业消息</b>', '<span class="en">The new EU efficiency rule takes effect in September — it may affect your range.</span>'],
        ]))
    secs.append(h2('fourteen', '03', '14 天跟进序列：逐封看') + mail(
        [('D0', '首封（三行法则）'), ('Subject', '36W panel for Weber Retail\'s outdoor range')],
        ['Hi Anna,', '…（见模块 02 的完整示例）'],
        '首封只做一件事：换一次回复。') + mail(
        [('D3', '补一条价值'), ('Subject', 'Re: 36W panel for Weber Retail\'s outdoor range')],
        ['Hi Anna,',
         'One quick follow-up with something useful: a short case from a German retail chain that moved its 4000K storefront panels to our 36W model. Lighting cost per store dropped about 15%, and the first delivery arrived in 28 days.',
         'If it is useful, I can send the one-page case — no deck, just the numbers.'],
        '带一个新东西（案例 + 数字），并且仍然是低门槛请求。') + mail(
        [('D7', '换角度：样品 / 测试'), ('Subject', 'A 36W sample for your tests?')],
        ['Hi Anna,',
         'Another thought: if a full order is too early, we can send two 36W samples by DHL this week, free of charge. Certification files come with them, so your team can test them without paperwork.',
         'Should I arrange the samples, or is there someone else I should send them to?'],
        '换的是「门槛」：不用谈订单，先寄样。最后的问句给了对方一个转给同事的理由。') + mail(
        [('D14', '二选一 · 只要一个字'), ('Subject', 'Re: 36W panel for Weber Retail')],
        ['Hi Anna,',
         'I do not want to fill your inbox. One quick question: should I keep the 36W price open until the end of May, or hold off until your next buying cycle?',
         'A one-word reply — "keep" or "hold" — is enough.'],
        '这封常是整条序列回复最高的一封：回一个字就行，而且听起来像你在帮他做决定。'))
    secs.append(h2('nosorry', '04', '不写 just following up：六句替换') + p('<span class="en">Just following up</span> 只传达一件事：你在催。换成<strong>给对方的信息</strong>，同样意思，完全不同的打开率。') + table(
        ['别写', '改成'], [
            [b('Just following up on my last email.'), g('One quick update on the 36W panels — and a new case you may find useful.')],
            [b('Did you receive my email? / Did you get my last message?'), g('In case my last note got buried, here is the one-line version: …')],
            [b('Still waiting for your reply.'), g('If this is not a priority right now, just tell me and I will come back in Q3.')],
            [b('Sorry to bother you again.'), g('Last note from me on this — I will leave it here unless I hear back.')],
            [b('Please contact me as soon as possible.'), g('Should I keep the price open for you until 30 May?')],
            [b('Any update?'), g('Would a sample or a price sheet be more useful at this stage?')],
        ]))
    secs.append(errs('errors', '05', '中式纠错：跟进', [
        [b('Sorry to disturb you again and again.'), g('Last note from me on this — a one-line update and I will leave it here.'), '不低声下气；把「最后一次」写明反而有分寸'],
        [b('I think you have forgotten my email.'), g('In case my last note got buried, here is the one-line version.'), '不责怪对方；假设邮件被淹没，给对方台阶'],
        [b('Please reply me at your earliest convenience.'), g('Would "keep" or "hold" be the right answer for now?'), '不写「尽快」；给对方一个可以顺手回答的选择'],
    ]))
    secs.append(h2('track', '06', '追踪表：三列就够') + steps([
        ('第一列：谁', '公司 + 联系人 + 角色；同一公司有第二联系人时标注「未发」。'),
        ('第二列：到哪了', 'D0 / D3 / D7 / D14 / D30 的日期与状态；有回复就写对方原话关键词。'),
        ('第三列：下一步', '下一次联系的日期 + 要带的新信息。到了 D30 没回，转 <a href="/outreach/wake">沉默唤醒</a>。'),
    ]))
    T.module_page(CFG, 'followup', title='跟进节奏 3/7/14/30 · 外贸英语学习站',
        desc='开发信跟进节奏：D0 首封、D3 补价值、D7 换角度、D14 二选一、D30 告别；每次带新信息，14 天序列示例，不写 just following up 的六句替换。',
        eyebrow='模块 03 · 客户开发与跟进', h1='跟进节奏', toc=toc, secs=secs,
        lead='大部分回复不是来自第一封，而是第二到第四封。区别在于：每次跟进都<strong>带一点新的东西</strong>——一个案例、一份样品方案、一个只要回一个字的问题。不写 <span class="en">just following up</span>。',
        prev=('/outreach/first', '第一封开发信'), next_=('/outreach/wake', '沉默唤醒'))


# =====================================================================  M4 沉默唤醒
def build_wake():
    toc = [('four', '四扇门'), ('angle', '换角度'), ('contact', '换联系人'), ('channel', '换渠道'), ('breakup', '告别式邮件'), ('errors', '中式纠错')]
    secs = []
    secs.append(h2('four', '01', '四扇门：走完一轮没回，换一条路') + p('D30 告别信之后，别把「没回」当成「永不」。沉默的客户适合<strong>换一扇门</strong>再试一次，每次只换一样。') + table(
        ['换什么', '什么时候用', '怎么做', '注意'], [
            ['<b>换角度</b>', '同一联系人，三个角度都用过', '新价格、新认证、新案例、对方公司新动态', '新邮件新主题行，不挂在旧线程下'],
            ['<b>换联系人</b>', '原联系人两周无动静，或判断找错了人', '换岗位（产品 / 老板 / 另一采购），可提及原联系人', '不告状、不抄送原联系人施压'],
            ['<b>换渠道</b>', '邮件进了垃圾箱或对方很少看邮件', 'WhatsApp、LinkedIn、电话各一次', '一条消息，不搬家；按当地时间'],
            ['<b>告别式邮件</b>', '三轮跟进无回', '三行：不追了、门开着、下次联系时间', '之后真的停，等到说的那个时间'],
        ]))
    secs.append(h2('angle', '02', '换角度：用对方的新变化当由头') + steps([
        ('先看有没有真变化', '对方新品上市、新开仓库、招聘、获得认证、行业新规生效——只要有一条，就值得重开一封新主题的邮件。'),
        ('用新主题重发', '<span class="en">Your new outdoor range: CE files for the 36W panels</span>。不写 <span class="en">Re: Re: …</span>，旧主题已经死了。'),
        ('第一行就交代为什么又来', '<span class="en">I know I wrote in March — this is a different angle, so I am sending it as a new note.</span>'),
    ]))
    secs.append(h2('contact', '03', '换联系人：找谁、怎么自报') + table(
        ['找谁', '怎么开口（三句）'], [
            ['<b>产品 / 工程</b>', '说明从哪知道对方：<span class="en">Anna suggested your team handles specification</span> 或 <span class="en">I cover lighting for Weber Retail</span>；再给一个技术点'],
            ['<b>老板 / 总经理</b>', '一句结果：<span class="en">A retailer in your market cut lighting cost about 15% with one switch.</span> 请求极短'],
            ['<b>原联系人的同事</b>', '<span class="en">I wrote to Anna in March about our 36W panels; I understand she may be on leave. Would you be the right person now?</span>'],
        ]) + callout('warn', '换联系人的边界', '只写「没收到回复」的原因中性表述（<span class="en">I understand she may be out of office</span>），不评价对方、不抄送施压。原联系人若回复「请不要再联系我」，立刻停止并记入排除名单。'))
    secs.append(h2('channel', '04', '换渠道：WhatsApp / LinkedIn / 电话') + table(
        ['渠道', '首条怎么写', '规矩'], [
            ['<b>WhatsApp</b>', '<span class="en">Hi Anna, this is Lin Tao from Brightline Lighting — I sent two emails about the 36W panels. Is WhatsApp easier? I can send the price sheet here.</span>', '只发一条；当地时间工作时间；先问「是否方便」；不连环催'],
            ['<b>LinkedIn</b>', '<span class="en">Hi Anna — I tried emailing about 36W panels for your outdoor range. Happy to send a one-page spec sheet here if useful.</span>', '连接请求附一句话；不加好友就换邮件，不反复申请'],
            ['<b>电话</b>', '<span class="en">Hello, this is Lin Tao from Brightline Lighting — I emailed about the 36W panel. Is now a good time for a 30-second question?</span>', '说清来源与来意，见 <a href="/calls/framework">电话框架</a>；对方忙就约时间'],
        ]))
    secs.append(h2('breakup', '05', '告别式邮件：三行，真的停下来') + mail(
        [('Subject', 'Should I close the file on 36W panels?'), ('When', 'D30 之后，或换完渠道仍无回应')],
        ['Hi Anna,',
         'I have not heard back, so I will stop following up — I know this is not a priority right now.',
         'If 36W panels come up in your next buying cycle, just reply to this email and I will pick it up from there. I will check in once in September, in case things have changed.',
         'Best regards,<br />Lin Tao · Brightline Lighting'],
        '告别信常唤起回复，因为它<strong>不再要求任何东西</strong>。说「九月再问候」就真的等到九月；在那之前不再发任何邮件。') + callout('tip', '告别信之后：每季度一条有用的事', '不发「你好吗」。只发三类内容：价格窗口 / 新品 / 行业规则的变动（例如能效新规、认证更新）。每条附一句「no reply needed」。'))
    secs.append(errs('errors', '06', '中式纠错：唤醒', [
        [b('Why you don\'t reply my email?'), g('I have not heard back, so I will stop following up.'), '不质问；直接给台阶，让沉默变成双方的默契'],
        [b('This is the last time I contact you!'), g('I will check in once in September, in case things have changed.'), '告别信留时间点，不是最后通牒'],
        [b('（在 WhatsApp 连发 5 条消息）'), g('一条消息、一个信息，接一句 <span class="en">No problem if now isn\'t a good time.</span>'), '换渠道是换一条门路，不是换一个催的地方'],
    ]))
    T.module_page(CFG, 'wake', title='沉默客户唤醒：换角度、换人、换渠道 · 外贸英语学习站',
        desc='开发信无回应怎么办：换角度（新主题新由头）、换联系人（产品/老板/同事）、换渠道（WhatsApp/LinkedIn/电话）、告别式邮件三行范文与边界。',
        eyebrow='模块 04 · 客户开发与跟进', h1='沉默客户唤醒', toc=toc, secs=secs,
        lead='沉默不等于拒绝，常常只是<strong>没有找到回你的理由</strong>。走完跟进序列后，换一扇门再试一次：换角度、换联系人、换渠道，或者发一封不追了、但门开着的告别信。',
        prev=('/outreach/followup', '跟进节奏'), next_=('/outreach/keepdoor', '被拒后留门'))


# =====================================================================  M5 被拒后留门
def build_keepdoor():
    toc = [('formula', '固定结构'), ('notnow', '不是现在'), ('price', '价格太高'), ('supplier', '已有供应商'), ('calendar', '留门日历'), ('errors', '中式纠错')]
    secs = []
    secs.append(h2('formula', '01', '三种拒绝，同一个固定结构') + p('被拒绝时最怕做两件事：争辩、降价。正确顺序是<strong>承认 → 确认对方的情况 → 留门（给时间或给一个小动作）</strong>。') + table(
        ['对方说', '先承认', '再确认（不要辩）', '最后留门'], [
            ['<b>Not now</b>', '理解时机不合适', '问清大概是何时，或当前卡在哪', '按他说的时间记下，下次按时出现'],
            ['<b>Too expensive</b>', '接受预算是硬约束', '问一句和什么比：规格、数量还是条款', '给一个换配置 / 换量 / 换交期的选项'],
            ['<b>We have a supplier</b>', '认可对方的供应关系', '问一句对方比较看重什么', '定位第二供应商：寄样、比价或备选交期'],
        ]))
    secs.append(h2('notnow', '02', '「不是现在」：把时间定下来') + mail(
        [('Subject', 'Re: 36W panel for Weber Retail'), ('3 句结构', '承认 → 问时间 → 确认')],
        ['Hi Anna,',
         'Understood — timing matters more than a good quote.',
         'Just so I do not hassle you at the wrong moment: is this something for the next buying cycle, or for a project later in the year?',
         'I will note it and come back then — one short email, nothing more.'],
        '把「不是现在」变成<strong>一个具体的月份</strong>，你就不再是骚扰，而是在他说的时间出现。') + table(['他说', '可以回'], [
            ['<span class="en">We are not ready yet.</span>', '<span class="en">No problem. Should I check back in September, or wait until you contact me?</span>'],
            ['<span class="en">Send me something to keep.</span>', '<span class="en">Will do — I will send a one-page spec sheet and nothing else. I will check in once in Q3.</span>'],
        ]))
    secs.append(h2('price', '03', '「价格太高」：先问比的是什么，再给选项') + table(
        ['别做', '可以问 / 可以说'], [
            [b('马上降价 10%'), '<span class="en">Could you share what it is being compared with — another supplier\'s quote, the current price, or the budget for the project?</span>'],
            [b('You get what you pay for.'), '<span class="en">Our price includes CE and RoHS reports and a 28-day lead time; if those are not required, we can also quote a simpler version.</span>'],
            [b('我们是最便宜的'), '<span class="en">If the volume were 1,000 pieces instead of 500, the unit price would come down to USD 11.60.</span>'],
        ]) + steps([
            ('第一种可能：比错了规格', '参数不同（色温、显指、质保年限）→ 给一个<strong>同规同配</strong>的对照，不降价，讲清为什么不同。'),
            ('第二种可能：价格真的高', '给三个不降价的选项：换量（MOQ）、换配置、换交期或 Incoterm。'),
            ('第三种可能：预算不够', '先给一个可在预算内的入门型号或更小订单，保住关系，下次再谈主型号。'),
        ]))
    secs.append(h2('supplier', '04', '「已有供应商」：把自己放到第二顺位') + mail(
        [('Subject', 'A second source for your 36W panels'), ('3 句结构', '认可 → 定位 → 低成本动作')],
        ['Hi Anna,',
         'Thanks for being direct — a good supplier is hard to replace, and I would not ask you to.',
         'Most of our retail customers started with us as a second source: we sent a sample for comparison and quoted two lead-time options, so their buyers had a fallback when the main line ran late.',
         'If it is useful, I can send two samples for your next comparison round. If not, I will check in once next year.'],
        '「第二供应商」是真实存在的采购策略，不是话术。不贬低现有供应商，只把自己放在<strong>备选、比价、补货</strong>的位置上。') + callout('tip', '别问的两种问题', '不问 <span class="en">How much are you paying now?</span>（对方不会说，还显得冒犯）；不要求 <span class="en">Give me a chance!</span>（把对方放到施舍的位置）。改问 <span class="en">What matters most in your current setup — price, lead time, or flexibility?</span>'))
    secs.append(h2('calendar', '05', '留门日历：记下三个 revisit 日期') + table(
        ['记什么', '怎么记', '到点写什么'], [
            ['<b>对方给的月份</b>', '<span class="en">Should I check back in September?</span> → 记 9 月第一个工作日', '一条有用的信息（新品 / 价格窗口 / 新规），不写「还记得我吗」'],
            ['<b>行业节点</b>', '展会前 6 周、旺季前 2 个月、新规生效前 3 个月', '「你们下季度的计划里…」一句帮他做规划'],
            ['<b>每次被拒的理由</b>', '价格 / 时机 / 供应商 / 没预算', '下次带着对应解释或方案，只提一件事'],
        ]))
    secs.append(errs('errors', '06', '中式纠错：被拒', [
        [b('Why? Our price is already the lowest!'), g('Thanks for letting me know. Could you share what it is being compared with?'), '被拒不是辩论的开场；先问清比较基准'],
        [b('OK, then I will give you 10% discount.'), g('If the volume were 1,000 pieces, the unit price would be USD 11.60.'), '不立刻降价；用条件换价格'],
        [b('You should try our product, it is much better than your supplier.'), g('I would not ask you to replace a good supplier — would a sample for comparison be useful?'), '不贬低现有供应商；把自己放在第二顺位'],
    ]))
    T.module_page(CFG, 'keepdoor', title='被拒后留门：不是现在、价格太高、已有供应商 · 外贸英语学习站',
        desc='客户拒绝后怎么回：not now / too expensive / we have a supplier 三种回应的固定结构（承认→确认→留门）、范文与留门日历，附中式纠错。',
        eyebrow='模块 05 · 客户开发与跟进', h1='被拒后留门', toc=toc, secs=secs,
        lead='被拒绝不是结束，是第一次真正的对话。三种最常见的拒绝——<strong>不是现在、价格太高、已有供应商</strong>——各有固定接法：先承认，再问清，最后留一扇门。不争辩，也不当场降价。',
        prev=('/outreach/wake', '沉默唤醒'), next_=('/outreach/repeat', '转介绍与复购'))


# =====================================================================  M6 转介绍与复购
def build_repeat():
    toc = [('referral', '转介绍请求'), ('greeting', '节日与年度问候'), ('newproduct', '新品推荐'), ('wakeold', '老客户唤醒'), ('errors', '中式纠错'), ('map', '90 天客户地图')]
    secs = []
    secs.append(h2('referral', '01', '转介绍请求：在对方最满意的时刻开口') + p('转介绍不是「帮我介绍客户」，而是<strong>问一个具体的人或一类公司</strong>。时机比措辞重要：交付顺利、对方夸了你、或者刚解决完一个问题。') + steps([
        ('时机', '对方说 <span class="en">Good job</span> / <span class="en">The samples look great</span> / 第一单顺利到货后一周内。'),
        ('问法', '<span class="en">You mentioned other buyers in your group — would it make sense for me to send them the same one-pager?</span>'),
        ('降低负担', '你起草、对方转发；给一段可以直接复制的话，别让人替你写推荐信。'),
    ]) + mail(
        [('Subject', 'Re: Your 36W order — one small question'), ('时机', '首单到货后一周内')],
        ['Hi Anna,',
         'Glad the first batch arrived on time and tested well.',
         'One small question: do you know another retailer or distributor who is also reviewing 36W panels? If so, would it be useful for me to send them the same one-page spec sheet?',
         'I can draft a short note you could forward — three lines, no pressure to reply. And of course, thank you for your business.'],
        '「我可以起草三行、你只需转发」把转介绍的成本降到最低。对方拒绝了也完全不尴尬。'))
    secs.append(h2('greeting', '02', '节日与年度问候：不带推销，才有人读') + table(
        ['时机', '发什么', '别做什么'], [
            ['<b>圣诞 / 新年</b>', '一句感谢 + 一句来年计划；不发产品图', '不群发带促销的贺卡；不群发 BCC'],
            ['<b>农历新年</b>', '告诉对方工厂放假与复工时间，这才是他关心的信息', '不写长段文化介绍'],
            ['<b>斋月 / 排灯节 / 当地节日</b>', '简短祝福（各地分寸见跨文化主题）', '不正逢宗教节日推新品'],
            ['<b>年度回顾</b>', '一年合作的数据：出货批次、准时率、省下的成本', '不列要求对方签更多单的「目标」'],
        ]) + p('问候信的检验标准：<strong>如果去掉公司名再看一遍，是否仍像写给这个人的</strong>。如果只是把模板改个称呼，就不发。'))
    secs.append(h2('newproduct', '03', '新品推荐给老客户：三段式') + table(
        ['段', '写什么', '例'], [
            ['<b>为什么你会需要</b>', '和旧款的差异、和他生意的关系', '<span class="en">The new 40W replaces the 36W at the same size — 10% more light for the same fixture.</span>'],
            ['<b>证据</b>', '参数对照 / 测试 / 认证 / 其他客户反馈', '<span class="en">Same 600×600 footprint, same driver, and the CE report is already on file with your team.</span>'],
            ['<b>小门槛试用</b>', '样品或小批量换新，不要求整柜', '<span class="en">Would two samples on your next order help you test it in store?</span>'],
        ]) + callout('tip', '老客户不需要再自我介绍', '第一句直接说新品与他的关系，不再写「我们是一家 LED 面板制造商…」。你和他已经合作过，开头只需要一句话：<span class="en">A quick note about a new version of the 36W panel you tested last year.</span>'))
    secs.append(h2('wakeold', '04', '老客户唤醒：半年、换人、或者突然安静') + table(
        ['情形', '第一封怎么写（三行）'], [
            ['<b>半年没下单</b>', '<span class="en">It has been about six months since your last order — is 36W still the main model for you, or has the spec moved on?</span>'],
            ['<b>对方换人</b>', '<span class="en">I worked with Anna on your 36W orders last year; would you be the new contact for lighting sourcing? I can send the last spec sheet and prices.</span>'],
            ['<b>合作过但不再回复</b>', '<span class="en">No reply needed — I am updating our order records and wondered if anything changed on your side.</span>'],
        ]) + p('老客户唤醒不需要「惊喜」。只要证明三件事：<strong>你还记得他的规格</strong>、<strong>价格条款还在</strong>、<strong>他现在发一句话就能重新下单</strong>。'))
    secs.append(errs('errors', '05', '中式纠错：转介绍与复购', [
        [b('Can you introduce me to more customers?'), g('Do you know another retailer who is also reviewing 36W panels?'), '把问题具体到「一个人 / 一类公司」'],
        [b('Hope we can have more cooperation in the new year!'), g('Your 36W orders shipped on time 8 of 8 times last year — same lead time for the new season.'), '问候里给一条只有老客户才有的真实数据'],
        [b('We have many new products, please see the attached catalog.'), g('The new 40W replaces the 36W at the same size — would two samples help you test it?'), '不群发目录；只推一款和他相关的'],
    ]))
    secs.append(h2('map', '06', '90 天客户地图：把一次成交变成一串') + steps([
        ('第 0–7 天', '交付后问候 + 确认签收 / 使用；顺手要一次转介绍（本节 01）。'),
        ('第 30 天', '使用反馈：<span class="en">How are the panels performing in store?</span> 记录可复用的数据或照片。'),
        ('第 60 天', '给一条有用的信息（价格窗口 / 新品 / 行业规则）；不生硬推销。'),
        ('第 90 天', '复购或换季提醒：<span class="en">Your next buying cycle starts in June — should I hold the current price until then?</span>'),
    ]))
    T.module_page(CFG, 'repeat', title='转介绍与复购：把一次成交变成一串 · 外贸英语学习站',
        desc='老客户转介绍请求的时机与句型、节日与年度问候的分寸、新品推荐三段式、老客户唤醒三行写法与 90 天客户地图。',
        eyebrow='模块 06 · 客户开发与跟进', h1='转介绍与复购', toc=toc, secs=secs,
        lead='开发一个新客户要发 20 封邮件；<strong>让老客户多下一单，只要一封</strong>。这个模块讲三件事：什么时候、怎么开口要转介绍；问候与新品怎么发才不像推销；老客户突然安静时，第一封怎么写。',
        prev=('/outreach/keepdoor', '被拒后留门'), next_=('/outreach/templates', '12 份模板库'))


# =====================================================================  模板
def build_templates():
    vars_ = [
        ('Customer', '客户称呼', 'Anna / Mr. Weber'),
        ('TheirCompany', '客户公司', 'Weber Retail'),
        ('Role', '对方职位 / 方向', 'Head of Lighting'),
        ('MyName', '你的名字', 'Lin Tao'),
        ('Company', '你的公司', 'Brightline Lighting'),
        ('Product', '产品', '36W LED panel'),
        ('Value', '能带来的结果', 'about 15% lower lighting cost'),
        ('Proof', '证据 / 案例', 'a German retail chain'),
        ('Source', '从哪认识对方', 'your website'),
        ('Link', '资料链接', 'brightline-lighting.example/36w'),
        ('OptionA', '二选一 · A', 'keep the price until 31 May'),
        ('OptionB', '二选一 · B', 'hold off until your next cycle'),
        ('RevisitMonth', '下次联系月份', 'September'),
        ('MyPhone', '电话 / WhatsApp', '+86 574 5550 1234'),
    ]
    tpls = [
        ('01 首封开发信 · 有联系人', '三行法则 · 约 110 词',
         '三行：为什么是你 / 能解决什么 / 低门槛问题', '中性',
         """Hi {{Customer}},

I came across {{TheirCompany}}'s range on {{Source}} — I noticed {{Product}} is not in the line yet.

We supply {{Product}} to {{Proof}}. One result: {{Value}}, and the first delivery arrived in 28 days.

Would it be useful if I sent a one-page spec sheet and our price for 500 pieces? It takes about 30 seconds to read.

Best regards,
{{MyName}}
{{Company}}
{{MyPhone}}""",
         '第一封不带附件、不放目录。第一行用你真正看到的观察替换，别写公司简介。'),
        ('02 首封开发信 · 只有 info@', '请对方转交',
         '三句：请转交 → 三行法则 → 回复即发',
         '中性',
         """Hi,

Could you pass this to whoever handles {{Product}} sourcing? I could not find a name on the site.

We supply {{Product}} to {{Proof}} — one result: {{Value}}, with CE and RoHS reports included and a 28-day lead time.

If whoever handles this would like a one-page spec sheet, a quick reply to this email is enough. Thank you for your help.

Best regards,
{{MyName}} · {{Company}} · {{MyPhone}}""",
         '公共邮箱也能约到人：别写 To Whom It May Concern，第一句直接请对方帮忙转交。'),
        ('03 跟进 D3 · 补一条价值', '一次只加一个新东西',
         '案例 / 数字 / 一张图；结尾仍是小问题',
         '中性',
         """Hi {{Customer}},

One quick update on my last note, with something useful.

{{Proof}} moved its panels to our {{Product}} and saw {{Value}}. The first order arrived in 28 days, and the certification files came with it.

If it helps, I can send a one-page spec sheet or a sample for testing — both take a single reply.

Best regards,
{{MyName}} · {{Company}}""",
         'D3 的关键是「上一封没说过的东西」。不要写 Just following up。'),
        ('04 跟进 D7 · 换角度（样品）', '降低门槛 · 不要求下单',
         '先寄样，再问该寄给谁',
         '中性',
         """Hi {{Customer}},

Another thought: if a full order is too early, we can send two {{Product}} samples by DHL this week, free of charge. The test reports and one-page spec sheet come with them.

Should I arrange the samples, or is there someone else on your {{Role}} team who should receive them?

Best regards,
{{MyName}} · {{Company}}""",
         'D7 换的是门槛：不用谈订单，先寄样。问「寄给谁」还顺手把第二联系人问了出来。'),
        ('05 跟进 D14 · 二选一', '只要回一个字',
         '2–3 行；给对方一个轻松的出口',
         '友好',
         """Hi {{Customer}},

I do not want to fill your inbox. One quick question: should I {{OptionA}}, or {{OptionB}}?

A one-word reply is enough. Either way, thank you for reading this far.

{{MyName}} · {{Company}}""",
         '整条序列里回复率最高的一封。两个选项都要对你有用：不管回哪个，对话都继续。'),
        ('06 D30 告别信 · 留门', '真的停下来',
         '三行：不追了 / 门开着 / 下次时间',
         '中性',
         """Hi {{Customer}},

I have not heard back, so I will stop following up — I know this is not a priority right now.

If {{Product}} comes up in your next buying cycle, just reply to this email and I will pick it up from there. I will check in once in {{RevisitMonth}}, in case things have changed.

Best regards,
{{MyName}} · {{Company}} · {{MyPhone}}""",
         '告别信常换来回复，因为它不再要求任何东西。说 {{RevisitMonth}} 就真的等到那个月。'),
        ('07 沉默唤醒 · 换联系人', '对方公司的新岗位',
         '不评价原联系人；一句话说明来意',
         '中性',
         """Hi {{Customer}},

I wrote to my earlier contact at {{TheirCompany}} about {{Product}} but did not hear back — I understand priorities change.

Would you be the right person for {{Role}}, or could you point me to whoever is? I can send a one-page spec sheet and a price for 500 pieces.

Best regards,
{{MyName}} · {{Company}} · {{MyPhone}}""",
         '抄送原联系人施压是禁忌。只说「没有回音」，不评价、不追问。'),
        ('08 换渠道 · WhatsApp / LinkedIn', '一条消息，不搬家',
         '自报 → 说明之前发过邮件 → 问是否方便',
         '友好',
         """LinkedIn / WhatsApp first message:

Hi {{Customer}}, this is {{MyName}} from {{Company}} — I sent two emails about {{Product}}. Is this a better way to reach you?

Happy to send the one-page spec sheet here, or I can go back to email. No problem at all if now is not a good time.

{{MyPhone}}""",
         '只发一条；按对方当地时间的工作时段。发完就等，别在同一个渠道反复追。'),
        ('09 回复「不是现在」', 'Not now',
         '承认 → 问时间 → 确认，不再推销',
         '中性',
         """Hi {{Customer}},

Understood — timing matters more than a good quote.

Just so I do not reach out at the wrong moment: is this for your next buying cycle, or for a project later in the year? I will note the date and come back to you in {{RevisitMonth}} with one short email.

Best regards,
{{MyName}} · {{Company}}""",
         '把「不是现在」变成一个具体月份。对方给了时间，就不再是骚扰。'),
        ('10 回复「价格太高」', 'Too expensive',
         '先问比较基准，再给选项，不当场降价',
         '中性',
         """Hi {{Customer}},

Thanks for being open about price. Could you share what it is being compared with — another quote, your current price, or the project budget for {{Product}}?

Our price includes the CE and RoHS files and a 28-day lead time. If those are not needed, I can also quote a simpler version. And at 1,000 pieces the unit price comes down.

Would it help to see both options side by side on one page?

Best regards,
{{MyName}} · {{Company}}""",
         '先问「和什么比」。参数不同、数量不同、条款不同，价格就没有可比性。'),
        ('11 回复「已有供应商」', 'We have a supplier',
         '认可 → 定位第二供应商 → 低成本动作',
         '中性',
         """Hi {{Customer}},

Thanks for being direct — a good supplier is hard to replace, and I would not ask you to.

Most of our customers started with us as a second source: we sent a sample for comparison and quoted two lead-time options, so their buyers had a fallback when the main line ran late.

Would two samples for your next comparison round be useful? If not, I will check in once in {{RevisitMonth}}.

Best regards,
{{MyName}} · {{Company}}""",
         '不贬低现有供应商。「第二供应商」是真实存在的采购策略，把自己放到第二顺位。'),
        ('12 转介绍请求', '首单到货后一周内',
         '感谢 → 问一个具体的人或公司 → 你来起草',
         '友好',
         """Hi {{Customer}},

Glad the first batch of {{Product}} arrived on time and tested well — thank you again for your business.

One small question: do you know another retailer or distributor who is also reviewing {{Product}}? If so, would it be useful for me to send them the same one-page spec sheet?

I can draft a three-line note you could simply forward — no reply needed from you, and no pressure at all.

Best regards,
{{MyName}} · {{Company}} · {{MyPhone}}
{{Link}}""",
         '找对方最满意的时刻开口；问具体的人，不问「多介绍几个客户」。'),
    ]
    T.templates_page(CFG, 'templates',
        title='开发与跟进模板库 · 外贸英语学习站',
        desc='12 份客户开发与跟进模板：首封开发信（有联系人/只有 info@）、D3/D7/D14/D30 跟进序列、换联系人、换渠道、三种拒绝回复、转介绍请求；14 个变量一次填写。',
        eyebrow='开发跟进模板库 · 12 份',
        h1='12 份，<br />从第一封开发信到转介绍',
        lead='首封 2 份 + 跟进序列 4 封（D3/D7/D14/D30）+ 唤醒与换渠道 2 份 + 拒绝回复 3 份 + 转介绍 1 份。上面一排填一次，下面 12 份里的占位符会同时替换——空格和大小写按你要的来，没填的 <span class="var-hl" style="color:var(--color-brand-light);font-weight:700">{{占位符}}</span> 会高亮，提醒你别把占位符发出去。',
        note='填空内容只存在你本机浏览器（localStorage），不会上传，也不会和邮件模板库、展会模板库、电话会议模板库串值。换设备或清缓存后需重填。',
        toolbar_key='outreach-tpl-vars', vars_=vars_, tpls=tpls,
        prev=('/outreach/repeat', '转介绍与复购'), next_=('/outreach/phrases', '70 条句式库'))


# =====================================================================  句式
def build_phrases():
    G = {}
    G['research'] = ('研究切入 · Research & Angle', [
        ("I came across Weber Retail's outdoor range on your website.", '我在贵司官网上看到了你们新上的户外系列。', '中性'),
        ('I noticed you have just added a new outdoor range.', '我注意到你们刚上了新的户外系列。', '中性'),
        ('Congratulations on the new warehouse in Leeds.', '恭喜你们在利兹的新仓启用。', '友好'),
        ('I saw you exhibited at Light+Building this year.', '我看到你们今年参加了 Light+Building 展。', '中性'),
        ('You cover the indoor range but not the 36W panel.', '你们做室内系列，但还没有 36W 面板。', '中性'),
        ('A retailer in your market cut lighting cost by about 15%.', '你们市场的零售商切换后照明成本降了约 15%。', '中性'),
        ('Is lighting sourcing handled by your team or by purchasing?', '照明采购是你们团队负责，还是采购部负责？', '中性'),
        ('Would you be the right person for this, or could you point me?', '这件事是您负责，还是可以帮我指个人？', '中性'),
        ('Could you pass this to whoever handles LED panels?', '能帮我转给负责 LED 面板的同事吗？', '中性'),
        ('I understand your team is expanding the store network.', '我了解到你们正在扩店。', '中性'),
        ('We focus on panels only — that keeps the price and lead time tight.', '我们只做面板——所以价格和交期能控住。', '中性'),
        ('We work with two retail chains in Germany on storefront lighting.', '我们和德国两家零售连锁合作店面照明。', '中性'),
    ])
    G['first'] = ('第一封信 · First Email', [
        ('Would it be useful if I sent a one-page spec sheet?', '需要我发一页规格书吗？', '中性'),
        ('It takes about 30 seconds to read.', '大约 30 秒就能读完。', '友好'),
        ('Would a quick look at two prices be worthwhile?', '快速看两个报价对您有价值吗？', '中性'),
        ('Would 500 pieces at this price work for a trial order?', '500 件按这个价做试单可以吗？', '中性'),
        ('We can send the price and the spec on one page.', '价格和规格，我们可以用一页发您。', '中性'),
        ('If it is not relevant, just reply "not now".', '如果不相关，回一句「not now」就好。', '友好'),
        ('Would it help if I sent our certification files?', '需要我把认证文件发过来吗？', '中性'),
        ('I can send two samples so your team can test them.', '我可以寄两个样品，让您团队测一下。', '中性'),
        ('Would your buyers be the right people to see this?', '这个是不是给你们的买手看更合适？', '中性'),
        ('Not the right contact? Reply "remove" and I will not email again.', '如果联系人不对，回「remove」我就不再打扰。', '中性'),
        ('Shall I send the one-pager, or would a 20-minute call be better?', '我发一页资料，还是 20 分钟通话更方便？', '中性'),
        ('Would it make sense to send this before your next buying cycle?', '在你们下个采购周期前发这个，合适吗？', '中性'),
    ])
    G['followup'] = ('跟进节奏 · Follow-up', [
        ('One quick update on my last note, with something useful.', '简单跟进一下，带一个可能有用的信息。', '中性'),
        ('In case my last note got buried, here is the one-line version.', '如果上一封被淹没了，这里是一句话版本。', '中性'),
        ('A quick case from a German retailer that made the switch.', '德国零售商切换后的一个简短案例。', '中性'),
        ('We can send two samples by DHL this week, free of charge.', '本周我们可以免费寄两个样品。', '友好'),
        ('The 36W price holds until 30 April.', '36W 的价格有效期到 4 月 30 日。', '中性'),
        ('Should I keep the price open, or hold off until your next cycle?', '我保留价格，还是等你们下一个周期？', '中性'),
        ('A one-word reply is enough.', '回一个字就行。', '友好'),
        ('Should I arrange the samples, or send them to someone else?', '我来安排寄样，还是寄给其他同事？', '中性'),
        ('I do not want to fill your inbox, so just one question this time.', '不想占满您的收件箱，这次只问一个问题。', '友好'),
        ('If this is not a priority now, I will come back in Q3.', '如果现在不急，我第三季度再来跟进。', '中性'),
        ('Last note from me on this — I will leave it here unless I hear back.', '关于这件事这是我最后一封，没回复我就先放这儿。', '中性'),
        ('Would a price sheet or a sample be more useful at this stage?', '现在阶段，报价单和样品哪个更有用？', '中性'),
    ])
    G['wake'] = ('沉默唤醒 · Wake-up', [
        ('I know I wrote in March — this is a different angle.', '我知道我 3 月写过——这次换个角度。', '中性'),
        ('I have not heard back, so I will stop following up.', '一直没有回音，我就不再追了。', '中性'),
        ('If 36W panels come up in your next buying cycle, just reply.', '下个采购周期如果用到 36W 面板，直接回我邮件。', '中性'),
        ('I will check in once in September, in case things have changed.', '9 月我会再问候一次，看看情况是否有变。', '中性'),
        ('I wrote to my earlier contact but did not hear back.', '我之前联系过一位同事，但没有收到回音。', '中性'),
        ('Would you be the right person for lighting sourcing now?', '现在照明采购是您负责吗？', '中性'),
        ('I understand priorities change — no problem at all.', '我理解优先级会变——完全没问题。', '友好'),
        ('This is Lin Tao from Brightline Lighting — I sent two emails.', '我是明辉照明的林涛——之前发过两封邮件。', '中性'),
        ('Is WhatsApp a better way to reach you?', '用 WhatsApp 联系您更方便吗？', '友好'),
        ('Happy to send the one-page spec sheet here, or go back to email.', '我可以在这一页发资料，也可以回到邮件。', '中性'),
        ('Last note from me — I will close the file unless I hear back.', '这是最后一封——没回音我就先归档了。', '中性'),
        ('Thank you for your time — and for reading this far.', '感谢您的时间，也谢谢您读到这里。', '友好'),
    ])
    G['objection'] = ('被拒留门 · Objections', [
        ('Understood — timing matters more than a good quote.', '理解——时机比好价格更重要。', '中性'),
        ('Is this for your next buying cycle, or a project later in the year?', '这是为下个采购周期，还是下半年的项目？', '中性'),
        ('I will note the date and come back to you then.', '我记下时间，到时候再联系您。', '中性'),
        ('Could you share what it is being compared with?', '能说一下是和什么在比吗？', '中性'),
        ('If the volume were 1,000 pieces, the unit price would come down.', '如果做到 1,000 件，单价可以降下来。', '中性'),
        ('Our price includes the certification files and a 28-day lead time.', '我们的价格含认证文件和 28 天交期。', '中性'),
        ('If those are not needed, we can also quote a simpler version.', '如果不需要这些，我们也能报一个简化版本。', '中性'),
        ('A good supplier is hard to replace, and I would not ask you to.', '好的供应商很难替代，我也不会让您换。', '中性'),
        ('Most customers started with us as a second source.', '大多数客户一开始是让我们做第二供应商。', '中性'),
        ('Would two samples for your next comparison round be useful?', '下次比价时寄两个样品，有用吗？', '中性'),
        ('What matters most right now — price, lead time, or flexibility?', '现在最关键的是什么——价格、交期还是灵活度？', '中性'),
        ('If it is not useful, I will check in once next year.', '如果没用，我明年再问候一次。', '友好'),
    ])
    G['repeat'] = ('转介绍与复购 · Referral & Repeat', [
        ('Glad the first batch arrived on time and tested well.', '很高兴首批货准时到达、测试顺利。', '友好'),
        ('Do you know another retailer reviewing 36W panels?', '您认识其他也在看 36W 面板的零售商吗？', '中性'),
        ('I can draft a three-line note you could simply forward.', '我可以起草三行文字，您只需转发。', '友好'),
        ('No reply needed from you, and no pressure at all.', '您不用回复，也完全没有压力。', '友好'),
        ('The new 40W replaces the 36W at the same size.', '新的 40W 与 36W 同尺寸，可直接替换。', '中性'),
        ('Would two samples on your next order help you test it in store?', '下次下单带两个样品，方便门店测试吗？', '中性'),
        ('It has been about six months since your last order.', '距上次下单大约半年了。', '中性'),
        ('Is 36W still the main model for you?', '36W 还是你们的主力型号吗？', '中性'),
        ('I can resend the last spec sheet and prices.', '我可以把上次的规格书和价格再发一遍。', '中性'),
        ('No reply needed — I am just updating our order records.', '不用回复——我只是在更新订单记录。', '中性'),
    ])
    groups = [(k, v[0], v[1]) for k, v in G.items()]
    n = sum(len(v[1]) for v in G.values())
    assert n == 70, n
    T.phrases_page(CFG, 'phrases',
        title='客户开发与跟进句式库 · 外贸英语学习站',
        desc='70 条客户开发与跟进短句：研究切入、第一封信、跟进节奏、沉默唤醒、被拒留门、转介绍与复购六组，中英对照并标语气。',
        eyebrow='开发跟进句式库 · 70 条',
        h1='70 条开发与跟进短句，按「写到哪一步」分类',
        lead='按一封开发信的旅程分：研究切入 → 第一封信 → 跟进 → 唤醒 → 被拒留门 → 转介绍复购。',
        placeholder='搜索英文或中文，例如：sample、跟进、价格、转介绍…',
        groups=groups, prefix='o',
        prev=('/outreach/templates', '12 份模板库'), next_=('/outreach/checklist', '10 项检查清单'))


# =====================================================================  清单
def build_checklist():
    toc = [('check', '10 项清单'), ('rhythm', '跟进节奏速查'), ('lost', '五个丢单瞬间')]
    groups = [
        ('开发前 · 3 项', [
            ('o1', '看过对方官网 / 社媒 / 展会名录，能说出一句只对他成立的观察', '不是「我是做 LED 的」，而是「你们新上的户外系列里没有 36W 面板」'),
            ('o2', '写对了人：有真名和职位；只有 info@ 时已写好「请转交」', '同一公司一轮只发一个人，不抄送第二位采购'),
            ('o3', '主题行含产品 + 对方公司，少于 60 字符，没有感叹号', '36W panel for Weber Retail\'s outdoor range'),
        ]),
        ('发出时 · 4 项', [
            ('o4', '正文 90–130 词，三行法则齐全：为什么是你 / 能解决什么 / 低门槛请求', '只问一个小问题，不要求对方做决定'),
            ('o5', '首封不带大附件；退订句、真实签名、公司地址都在', '回复即发资料；Not the right contact? Reply "remove".'),
            ('o6', '已记进追踪表：公司 / 联系人 / D0 日期 / 下一步日期', '同一联系人一轮最多四封：D3 / D7 / D14 / D30'),
            ('o7', '没有「just following up」「sorry to bother you」这类句子', '每封带一个新信息：案例 / 样品 / 价格有效期 / 认证 / 行业消息'),
        ]),
        ('有回复 / 被拒 · 3 项', [
            ('o8', '对方拒绝时，先承认，再问清，最后留门，不当场降价', 'Not now → 问月份；Too expensive → 问比较基准；Have a supplier → 做第二供应商'),
            ('o9', '对方给了时间就记进留门日历，到点带着新信息出现', '九月说的，九月发；不提前，不遗忘'),
            ('o10', '首单交付顺利后一周内，开口要一次具体转介绍', '问一个人或一类公司，并主动起草三行供转发'),
        ]),
    ]
    rhythm = table(['时间', '这一封只做什么', '示例开头'], [
        ['<b>D0</b>', '换一次回复（三行法则）', '<span class="en">I noticed your outdoor range has no 36W panel yet.</span>'],
        ['<b>D3</b>', '补一条新信息', '<span class="en">One quick update, with something useful.</span>'],
        ['<b>D7</b>', '换角度（样品 / 交期 / 认证）', '<span class="en">Should I arrange a sample, or send it to someone else?</span>'],
        ['<b>D14</b>', '二选一，只要一个字', '<span class="en">Should I keep the price open, or hold off?</span>'],
        ['<b>D30</b>', '告别信，真的停下来', '<span class="en">I will stop following up — I will check in once in September.</span>'],
    ])
    lost = steps([
        ('第一句讲自己', '「我们是 20 年经验的 LED 工厂」——对方还没找到读下去的理由。第一句必须是关于他的。'),
        ('一封问了三个问题', '「价格？交期？样品？」对方只回最后一个，或者一个都不回。一封一个问题。'),
        ('跟进只写「just following up」', '没有新信息 = 催。连着两封，对方就把你标记成垃圾邮件。'),
        ('被拒时当场降价', '「太贵了」你说「那我降 10%」——对方只学到了一件事：还能再压。'),
        ('说九月再联系，结果十月、十一月都没出现', '留门日历不落地，等于自己把门关上。到点就出现，每条只带一条有用的信息。'),
    ])
    after = [h2('rhythm', '02', '跟进节奏速查：D0 → D30') + rhythm,
             h2('lost', '03', '五个最容易丢单的瞬间') + lost]
    T.checklist_page(CFG, 'checklist',
        title='开发跟进检查清单 · 外贸英语学习站',
        desc='客户开发与跟进 10 项检查清单：开发前 3 项、发出时 4 项、有回复或被拒 3 项；勾选状态独立记在本机浏览器，不与邮件、展会、电话会议清单串值。',
        eyebrow='开发前 · 发出时 · 被拒后',
        h1='开发跟进检查清单',
        toc=toc, key='outreach-check', done_msg='可以发第一封了',
        lead='开发信丢单，多半不是英文错，而是<strong>少做了一个动作</strong>：没看过对方网站就发、一封问三个问题、跟进只写「just following up」、被拒当场降价。<br />这张清单分开发前、发出时、有回复 / 被拒三段共 10 项，勾选状态只存在本机浏览器，与邮件、展会、电话会议三份清单分开记。',
        intro_title='开发前 / 发出时 / 被拒后 10 项', groups=groups, after=after,
        prev=('/outreach/phrases', '70 条句式库'), next_=('/outreach/quiz', '8 题自测'))


# =====================================================================  自测
def build_quiz():
    C = '<span class="en">%s</span>'
    qs = [
        ('开场 · 第一行', '你只有 30 秒让对方读下去。下面哪个开场最合适？', [
            ('We are a leading LED manufacturer with 20 years of experience.', False),
            ('I noticed Weber Retail\'s new outdoor range does not include a 36W panel — that is the one we make.', True),
            ('Dear Sir or Madam, we would like to establish business relations with you.', False),
            ('Greetings from China! Please check our catalog attached.', False),
        ], '第一行只做一件事：证明<strong>你研究过他</strong>。具体到对方的产品线与你的关系，比任何公司介绍都有效。'),
        ('主题行', '下面哪个主题行最可能被打开？', [
            ('Cooperation / Business Proposal', False),
            ('RE: YOUR COMPANY — BIG DISCOUNT!!!', False),
            ('36W panel for Weber Retail\'s outdoor range', True),
            ('Hello from a LED factory', False),
        ], '主题行 = <strong>产品 + 对方公司</strong>，60 字符以内、无感叹号。泛泛的 Cooperation 每个供应商都写，等于没写。'),
        ('第一封的请求', '三行法则的最后一行，下面哪个最合格？', [
            ('Please send us your inquiry as soon as possible.', False),
            ('Would it be useful if I sent a one-page spec sheet? It takes 30 seconds to read.', True),
            ('Please find attached 12 pages of our catalog.', False),
            ('We look forward to your reply.', False),
        ], '低门槛请求 = 对方回一句就能做到的小事。问「要不要看」比「请发询盘」容易回；附件留到对方点头之后。'),
        ('跟进 D3', '首封发出 3 天没有回复，下面哪封跟进最合适？', [
            ('Just following up on my last email. Did you receive it?', False),
            ('One quick update with something useful: a German chain cut lighting cost about 15% after switching to our 36W panel.', True),
            ('Sorry to bother you again and again. Please reply.', False),
            ('We have not heard from you. Why?', False),
        ], 'D3 必须带<strong>上一封没有的新信息</strong>。「收到我的邮件了吗」只让对方感到被催；道歉和质问都不合适。'),
        ('跟进 D14', 'D14 那封你只想让对方回一个字。哪个问法最容易得到回复？', [
            ('Please give us your decision by Friday.', False),
            ('Should I keep the 36W price open, or hold off until your next buying cycle?', True),
            ('When will you place the order?', False),
            ('Are you interested in our products?', False),
        ], '二选一问题 + 「回一个字就行」= 回复成本最低。而且两个答案对你有用：一个继续谈，一个留到下次，对话都不会断。'),
        ('被拒 · 价格太高', '客户回复 <span class="en">Your price is too high.</span>，第一句怎么回？', [
            ('OK, we can give you 10% discount immediately.', False),
            ('Thanks for being open about price. Could you share what it is being compared with?', True),
            ('Our price is already the lowest. You get what you pay for.', False),
            ('Then I am afraid we cannot cooperate.', False),
        ], '不当场降价也不争辩。先问清<strong>比较基准</strong>：规格、数量还是条款不同，价格就没有可比性；然后再给不降价的选项。'),
        ('被拒 · 已有供应商', '客户说 <span class="en">We already have a supplier.</span>，下面哪种回应最专业？', [
            ('Your supplier is probably not as good as us.', False),
            ('I understand — a good supplier is hard to replace. Would two samples for your next comparison round be useful?', True),
            ('OK, please think about us when you need something.', False),
            ('We can beat their price by 20%!', False),
        ], '把自己定位成<strong>第二供应商</strong>：认可对方现有关系，只请求一个低成本动作（寄样、比价）。贬低对方和纯降价都只会降低可信度。'),
        ('转介绍', '首单到货后客户说 <span class="en">The samples look great.</span> 想请他转介绍，最合适的说法是？', [
            ('Can you introduce me to more customers?', False),
            ('Do you know another retailer who is also reviewing 36W panels? I can draft a three-line note you could forward.', True),
            ('Since you are happy, please recommend us to all your partners.', False),
            ('If you are satisfied, please leave us a 5-star review.', False),
        ], '转介绍要问<strong>具体的人或公司</strong>，并把对方的成本降到最低——你起草三行，他只需转发。泛泛的「多介绍几个客户」对方无法执行。'),
    ]
    T.quiz_page(CFG, 'quiz',
        title='开发跟进情景自测 · 外贸英语学习站',
        desc='8 道客户开发与跟进情景单选题：开场、主题行、请求、跟进、二选一、价格异议、已有供应商、转介绍，选完立刻判定并给解析。',
        eyebrow='开发跟进情景自测 · 8 题',
        h1='八个开发瞬间，看看你会怎么写',
        lead='每题一个真实场景——第一封怎么写、D3 怎么跟、被拒怎么接、什么时候要转介绍。选完立刻判定并给解析。错的题比对题有用：那就是你下一封开发信里会踩的坑。',
        questions=qs,
        msgs=('全对。三行法则、跟进节奏和留门这三件事，你已经可以放心上手了。', '基本过关，把错题的说明再看一遍，尤其是被拒和转介绍那两题。', '建议回到「三行法则」和「跟进节奏」再过一轮，再回来做一次。'),
        prev=('/outreach/checklist', '10 项检查清单'), next_=('/outreach/', '← 主题首页'))


if __name__ == '__main__':
    build_home()
    build_who()
    build_first()
    build_followup()
    build_wake()
    build_keepdoor()
    build_repeat()
    build_templates()
    build_phrases()
    build_checklist()
    build_quiz()
    print('outreach built: 11 pages')
