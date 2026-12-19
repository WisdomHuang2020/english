# -*- coding: utf-8 -*-
"""Topic 06 跨文化沟通（/culture/）：10 页（首页 + 6 模块 + 节日日历 + 句式 + 清单 + 自测）。
运行：python tools/build_culture.py
"""
import topiclib as T
from topiclib import h2, p, en, table, steps, mail, callout, cards

CFG = dict(
    key='culture', dir='culture', home='/culture/',
    brand_sub='外贸英语 · 跨文化沟通',
    nav=[
        ('/', '首页'), ('/culture/', '跨文化沟通'), ('/culture/calendar', '节日日历'),
        ('/culture/phrases', '句式库'), ('/contracts/', '合同条款'), ('/email/', '邮件英语'),
        ('/outreach/', '开发跟进'), ('/culture/checklist', '检查清单'), ('/culture/quiz', '自测'),
    ],
    foot_desc='外贸英语学习站。主题一《邮件英语》管写，主题二《展会与客户拜访》管面对面，主题三《电话与视频会议》管实时，主题四《客户开发与跟进》管第一封信，主题五《合同与条款》管白纸黑字，主题六《跨文化沟通》管「同一句话怎么说让人听得进去」：三个维度、十个区域、节日与工作周、谈判与决策链、面子与冲突。',
    foot_nav=[
        ('/', '首页'), ('/culture/', '跨文化沟通'), ('/culture/dimensions', '三个维度'),
        ('/culture/west', '欧美'), ('/culture/asia-mena', '中东·亚太·拉美·非洲'),
        ('/culture/holidays', '节日与工作周'), ('/culture/negotiation', '谈判与决策链'),
        ('/culture/conflict', '冲突与面子'), ('/culture/calendar', '节日日历'),
        ('/culture/phrases', '句式库'), ('/culture/checklist', '检查清单'), ('/culture/quiz', '自测'),
        ('/email/', '邮件英语'), ('/contracts/', '合同条款'), ('/outreach/', '开发跟进'),
        ('/glossary/', '行业词汇'), ('/culture/#faq', '常见问题'),
    ],
    foot_notes=[
        '内容基础：跨文化商务沟通参考《跨文化商务交际英语》（翁凤翔）、《Guide to Good Business Communications》《Talk English》与相关公开的跨文化沟通框架（直接度、关系前置、不确定性规避）。区域卡片描述的是常见商业倾向，不是对个人的判断；同一国家内的行业、企业规模与个人差异往往更大。',
        '节日日期：斋月、开斋节、排灯节、农历新年等随月亮或历法变动，以当地宗教机构或政府公告为准；表中日期为 2026–2027 年的常见估计，仅作排期参考。',
    ],
)


def b(s):
    return '<span class="bad">%s</span>' % s


def g(s):
    return '<span class="good">%s</span>' % s


def region(name, kicker, lines):
    body = '\n'.join('  <p>%s</p>' % x for x in lines)
    return '<div class="card" data-card="1">\n  <span class="kicker">%s</span>\n  <h3>%s</h3>\n%s\n</div>' % (kicker, name, body)


def regs(items, cols=2):
    return '<div class="grid grid--%d">\n%s\n</div>\n' % (cols, '\n'.join(items))


def case(title, situation, direct, better, why):
    return ('<div class="callout" data-case="1">\n'
            '  <span class="co-title">案例 · %s</span>\n'
            '  <p><b>情境</b>：%s</p>\n'
            '  <p><b>脱口而出</b>：%s</p>\n'
            '  <p><b>更得体</b>：%s</p>\n'
            '  <p class="mail-note">%s</p>\n'
            '</div>\n') % (title, situation, direct, better, why)


# =====================================================================  首页
def build_home():
    pr = cards([
        (None, 'Principle 01', '维度是假设，不是标签',
         '同一家公司里，采购和工程师可能来自两套完全不同的文化。先按维度<strong>猜一次</strong>，再根据对方的回信修正——不要把「你是德国人所以……」当成结论。', None),
        (None, 'Principle 02', '把话写到对方好回',
         '同一句意思有三档：直接 / 中性 / 委婉。给足面子的同时，<strong>别把请求模糊掉</strong>：委婉的句子后面也要带日期、数量或二选一。', None),
        (None, 'Principle 03', '时间表也是文化',
         '工作日、周末、斋月、农历新年、夏休——你的交期与催款节奏，要放在对方的日历上看。', None),
    ], 3)

    five = steps([
        ('看维度', '直接度、关系前置、不确定性规避：先判断对方更吃「直说」还是「绕说」，更看「关系」还是「进度」，更怕「模糊」还是「死板」。'),
        ('认区域', '十个区域卡片各记四件事：节奏、决策链、偏好、一个提醒。看完只留一句：这个人此刻的处境是什么。'),
        ('排对日历', '发信、约访、催事之前，先过一眼节日日历与工作周：斋月白天、农历新年前两周、圣诞假期，结果完全不同。'),
        ('谈之前想清楚', '谁拍板、价格怎么谈、口头承诺怎么落纸、沉默是什么意思——这四件事在谈判前备好。'),
        ('冲突时留面子', '对海外客户或外籍同事，优先私下说、给替代、给时间；公开纠错几乎总要付代价。'),
    ])

    mods = cards([
        ('/culture/dimensions', 'Module 01', '三个维度用起来', '直接度、关系前置、不确定性规避；读信号；同一句话三档对照；2 组案例。', '<span class="badge badge--live">10 分钟</span>'),
        ('/culture/west', 'Module 02', '区域画像 A：欧美', '德国、美国、英国、南欧四张卡与一表对照；称呼、邮件长度与时间的三件实务。', '<span class="badge badge--live">10 分钟</span>'),
        ('/culture/asia-mena', 'Module 03', '区域画像 B：更多地区', '海湾、东南亚、拉美、日韩、印度、非洲六张卡；节奏、决策链、偏好与工具。', '<span class="badge badge--live">12 分钟</span>'),
        ('/culture/holidays', 'Module 04', '节日、宗教与工作周', '工作周与周末、斋月、农历新年、排灯节、圣诞与复活节；什么时候发信与约访。', '<span class="badge badge--live">10 分钟</span>'),
        ('/culture/negotiation', 'Module 05', '谈判风格与决策链', '谁拍板、价格文化、承诺方式、沉默与节奏；4 种常见表达的真实含义。', '<span class="badge badge--live">10 分钟</span>'),
        ('/culture/conflict', 'Module 06', '冲突、面子与向上沟通', '给面子的说法、四种不伤关系的「不」、纠错与语气；写给同僚和客户的差别。', '<span class="badge badge--live">8 分钟</span>'),
    ], 3)

    faq = cards([
        (None, 'FAQ', '这套内容会和邮件主题的「五个国家画像」重复吗？',
         '不会。邮件主题讲的是<strong>怎么写</strong>（收信人对语气的偏好）；这里讲<strong>怎么读和怎么接</strong>——实时对话、会议、节日、谈判、冲突，覆盖的区域也更多。', None),
        (None, 'FAQ', '这么说，不同国家的人真的不一样？',
         '有统计上的倾向，但每个人都是行业、公司、代际、经历的组合。区域卡片只提供一个<strong>初始假设</strong>：用来决定第一封怎么称呼、第一句话说什么，之后按对方真实反应修正。', None),
        (None, 'FAQ', '对方很含蓄，我该怎么确认他是不是拒绝？',
         '用「下一步」式提问代替追问态度：<span class="en">May I ask what the next step would be on your side, and when is a good time to follow up?</span> 看对方给不给具体动作；只给客套不给动作，多半就是婉拒。', None),
        (None, 'FAQ', '节日问候发英文还是中文？发错了会不会失礼？',
         '要送在对方的节日上：开斋节、排灯节、农历新年、圣诞各有各的节点；一句话、不带推销、用对方语言+英文都可以。宁可少发，不要群发。', None),
        (None, 'FAQ', '线上会议里怎么照顾不同时区和层级？',
         '开会时间轮着让，写明时区；点名让职级低的人先说话，避免让老板先定调；会后纪要写清谁负责，不写「大家讨论认为」。', None),
        (None, 'FAQ', '同事来自别的文化，我应该直接说还是绕着说？',
         '先按工作场景：书面比口头留余地；对外用中性偏委婉，对内用事实与截点；需要纠正时<strong>私下 + 具体 + 给替代</strong>，不要公开评判人。', None),
    ], 2)

    main = """  <section class="hero">
    <div class="shell">
      <p class="eyebrow">主题六 · 跨文化沟通</p>
      <h1>同一句话，<br /><em>怎么说</em>才有人听得进去</h1>
      <p class="lead">
        跨文化不是学对方的习俗清单，而是<strong>把同一件事换成对方接得住的说法</strong>：该直说还是绕说、先谈关系还是先谈条款、
        给对方明确时间表还是留出弹性。这个主题用三个维度、十张区域卡、一份节日日历，
        再加上谈判、沉默与冲突里的分寸，教你在实时对话与长期合作里不踩雷。
      </p>
      <div class="hero-actions">
        <a class="btn" href="/culture/dimensions">从「三个维度」开始 →</a>
        <a class="btn btn--ghost" href="/culture/calendar">先看节日日历</a>
        <a class="btn btn--ghost" href="/culture/phrases">50 条分寸句式</a>
      </div>
      <div class="stats">
        <div class="stat"><b>10</b><span>区域卡片</span></div>
        <div class="stat"><b>50</b><span>分寸句式</span></div>
        <div class="stat"><b>8</b><span>情景案例</span></div>
        <div class="stat"><b>10</b><span>情景自测</span></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>三条分寸原则</h2>
        <span class="hint">文化差异不是玄学，是可观察、可练习的说话方式</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>跨文化沟通的五步</h2>
        <span class="hint">按一次对外接触的先后排</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>六个模块</h2>
        <span class="hint">维度 → 区域 → 日历 → 谈判 → 冲突，逐层具体</span>
      </div>
      %s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>同一件事的三档说法</h2>
        <span class="hint">先给一个直观对照；更多见 <a href="/culture/phrases">50 条分寸句式</a></span>
      </div>
      %s
      <div class="callout callout--tip">
        <span class="co-title">一条底线</span>
        无论哪一档，<strong>请求都要能被执行</strong>：带上日期、数量或二选一。「方便的时候看一下」不是委婉，是把球踢回去。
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
        建议按 01 → 06 的顺序看。每个模块读完，把 <a href="/culture/calendar">节日日历</a> 存下来当排期表，
        <a href="/culture/phrases">50 条分寸句式</a> 每天过三档；下封对外邮件发出前用 <a href="/culture/checklist">8 项清单</a> 勾一遍，
        最后做 <a href="/culture/quiz">10 题情景自测</a>。
      </div>
    </div>
  </section>
""" % (pr, five, mods, table(['场景', '直接', '中性', '委婉'], [
        ['拒绝高价', '<span class="en">Your price is too high.</span>', '<span class="en">Our target is below this level.</span>', '<span class="en">Your price is a little above the budget for this project.</span>'],
        ['要求提前交期', '<span class="en">We need it sooner.</span>', '<span class="en">Could you pull the delivery forward to 20 May?</span>', '<span class="en">Would it be possible to look at an earlier date, say 20 May?</span>'],
    ]), faq)
    T.write('culture/index', T.doc(CFG, '/culture/', '跨文化沟通 · 外贸英语学习站',
        '外贸英语主题六：直接度/关系前置/不确定性规避三个维度、欧美与中东·亚太·拉美·非洲十张区域卡、节日宗教与工作周、谈判风格与决策链、冲突与面子；50 条分寸句式、8 组案例、8 项清单与 10 题自测。', main))


# =====================================================================  M1 三个维度
def build_dimensions():
    toc = [('three', '三个维度'), ('signal', '读信号'), ('switch', '同一句话三档'), ('cases', '2 组案例'), ('trap', '常见误判'), ('practice', '练法')]
    secs = []
    secs.append(h2('three', '01', '三个维度：每一条都对应一个具体动作') + table(['维度', '两端', '怎么看得出来', '你该怎么做'], [
        ['<b>直接度</b>', '直说（低语境）↔ 看话外（高语境）', '直方说 <span class="en">No, we can\'t.</span>；含蓄方说 <span class="en">We will consider it.</span>', '对直方：结论 + 理由 + 下一步；对含蓄方：用确认式提问，别把「考虑」当「同意」'],
        ['<b>关系前置</b>', '任务先行 ↔ 关系先行', '对方开场先问家庭、天气、假期；还是第一句就进入议题', '对方铺垫时别急着切正题：10 秒寒暄是投资；对任务先行者少寒暄'],
        ['<b>不确定性规避</b>', '需要明确规则 ↔ 容忍模糊、边做边调', '对方反复问 exact date / process / who;还是说 <span class="en">Let\'s see.</span>', '高规避方：给日期、责任人、备选；低规避方：也要把承诺写进邮件，不靠口头'],
    ]) + callout('tip', '三维度怎么用', '不要给国家整体打分。对<strong>这个人、这件事</strong>先做一个假设，观察一次回信就修正——维度是提问的起点，不是结论。'))
    secs.append(h2('signal', '02', '读信号：六句话，真实意思可能是') + table(['对方说', '常见的真实含义', '你接什么'], [
        ['<span class="en">We will consider it.</span>', '婉拒，或确实需要内部讨论', '<span class="en">May I ask what the next step would be on your side, and when would be a good time to follow up?</span>'],
        ['<span class="en">That\'s interesting.</span>（英式）', '保留意见，未必是称赞', '<span class="en">Would you prefer a different approach? I am happy to send alternatives.</span>'],
        ['<span class="en">I\'ll see what I can do.</span>', '没承诺，看情况', '<span class="en">Thank you — what date could I reasonably expect a yes or no?</span>'],
        ['<span class="en">Yes, insha\'Allah.</span>', '表达意愿，不等于日期确定', '<span class="en">Thank you. Could we agree on a date for the payment, so both teams can plan?</span>'],
        ['抄送了老板', '事情升级为正式流程', '停止单独跟进，等对方指示；回复保持简短、只陈述事实'],
        ['长邮件突然只回一个词 <span class="en">OK.</span>', '可能是「收到」，也可能是「到此为止」', '不要追问为什么；下一次改用短、具体、给选项的问法'],
    ]))
    secs.append(h2('switch', '03', '同一句话三档：直接 / 中性 / 委婉') + table(['场景', '直接', '中性', '委婉'], [
        ['拒绝报价', '<span class="en">Your price is too high.</span>', '<span class="en">Our target is below this level.</span>', '<span class="en">Your price is a little above the budget we set for this project.</span>'],
        ['催回复', '<span class="en">Please reply today.</span>', '<span class="en">Could you confirm by 17:00 today?</span>', '<span class="en">When you have a moment, could you confirm by 17:00 today?</span>'],
        ['说不', '<span class="en">No, we can\'t do that.</span>', '<span class="en">We can\'t offer that at this volume.</span>', '<span class="en">That may be difficult for us — could we look at an alternative with a smaller order?</span>'],
        ['指出错误', '<span class="en">You are wrong.</span>', '<span class="en">I think there may be a difference — I have 998 pcs against 1,000.</span>', '<span class="en">Just to make sure we have the same numbers — I have 998 pcs on my side. Could you check yours?</span>'],
        ['拒绝请求', '<span class="en">We cannot help.</span>', '<span class="en">That is not something we can commit to.</span>', '<span class="en">I am afraid we would not be able to commit to that — but we could do X instead.</span>'],
    ]))
    secs.append(h2('cases', '04', '两组案例：同一件事，两种说法') + case('德国客户的交期追问', '德国客户问：「Can you deliver two weeks earlier?」你不确定能不能，脱口而出：「No problem, we\'ll try.」',
        '<span class="en">No problem, we\'ll try.</span>（对方听到的是「可以」）',
        '<span class="en">I will check with production and confirm by 17:00 CET today whether we can pull it forward to 20 May. If not, I will propose the earliest date we can hold.</span>',
        '不确定性规避高的对方要的是<strong>确定的时间点与明确答案</strong>。说「try」在你这里是努力，在对方那里是承诺落空。') + case('南欧客户的寒暄开局', '西班牙客户接通电话先聊了 5 分钟周末和欧洲杯。你机不可失，立刻插入：「So, about the quotation…」',
        '<span class="en">So, about the quotation…</span>（打断关系铺垫）',
        '<span class="en">That sounds like a great weekend. Before we go into the quotation, how did the new store opening go?</span>',
        '对关系先行的对方，前 30 秒的寒暄就是正式开始；你急着切正题，换来的是后面价格寸步不让。') + mail(
        [('Pattern', '三种情况的选择'), ('Step', '先判断对方此刻的偏好，再选档位')],
        ['不确定 → 取<strong>中性</strong>；想建立关系或怕失面子 → 取<strong>委婉</strong>；对方任务先行、时间紧 → 取<strong>直接</strong>加理由。',
         '无论哪一档，最后都落到一个可执行的动作：日期、数量、二选一，或一句「下一步是谁做什么」。'],
        '三档不是三种性格，是三套工具。同一个人在不同邮件里也需要换档。'))
    secs.append(h2('trap', '05', '三个常见误判') + table(['误判', '实际', '改成'], [
        ['<b>「他不回 = 他拒绝」</b>', '可能在等内部审批、变量、或正在休假', '隔 3 天再发时带新信息，或换一位联系人；不做情绪解读'],
        ['<b>「他说 OK 就定了」</b>', '高语境里的 OK 可能只是收到了', '用「确认式复述」把口头变书面：<span class="en">So, to confirm: … — is that right?</span>'],
        ['<b>「德国人都直、美国人都随意」</b>', '行业、公司、个人差异更大', '按维度判断具体行为，不按国籍预判人；第一次接触先中性'],
    ]))
    secs.append(h2('practice', '06', '怎么练：改信三问') + steps([
        ('这句话对方要做什么动作？', '如果需要对方做的动作不明确，就是表达问题，不是文化问题。给动词与日期。'),
        ('对方如果不想答应，怎么拒绝不尴尬？', '留出「不伤面子地拒绝」的路径：给替代、给时间、给二选一。'),
        ('如果对方是「直说型」，这句话会怎样被读？', '把三档句子都读一遍，确认你的意思在每一档都不丢。'),
    ]))
    T.module_page(CFG, 'dimensions', title='跨文化三个维度：直接度、关系前置、不确定性规避 · 外贸英语学习站',
        desc='跨文化沟通三个维度（直接度、关系前置、不确定性规避）的判断与用法：读六句信号的潜台词、同一句话的直接/中性/委婉三档、2 组案例与常见误判。',
        eyebrow='模块 01 · 跨文化沟通', h1='三个维度用起来', toc=toc, secs=secs,
        lead='不用背一百个国家的习俗。先把<strong>直接度、关系前置、不确定性规避</strong>这三个维度变成三个问题：这句话对方会直着听还是绕着听？先谈事还是先谈人？要明确时间表还是要弹性？一个假设，一次观察，就能定下第一句话。',
        prev=('/culture/', '主题首页'), next_=('/culture/west', '欧美：区域画像 A'))


# =====================================================================  M2 欧美
def build_west():
    toc = [('cards', '四张区域卡'), ('compare', '一表对照'), ('practical', '三项实务'), ('case', '案例'), ('traps', '三个别想当然'), ('tip', '一句提醒')]
    secs = []
    secs.append(h2('cards', '01', '欧美四张卡：德国、美国、英国、南欧') + regs([
        region('德国 Germany', 'Region Card · 德国', [
            '<b>节奏</b>：计划与流程先行，回信不一定寒暄，但会认真读细节。',
            '<b>决策</b>：职责与流程清楚，工程/质量/采购各有把关，越级反而不受待见。',
            '<b>偏好</b>：精确数字、书面确认、全名与 <span class="en">Herr/Frau + 姓</span>；不写 <span class="en">Dear friend</span>。',
            '<b>一句提醒</b>：最敬业的做法是「给日期、给公差、给确认」，不是「我们一定尽力」。',
        ]),
        region('美国 United States', 'Region Card · 美国', [
            '<b>节奏</b>：直接、快、邮件短；先结论后理由。',
            '<b>决策</b>：授权明确，采购或负责人常可拍板；合同条款写得细。',
            '<b>偏好</b>：结果导向，第二次往来就可 <span class="en">Hi Anna / first name</span>；电话与视频随时可约。',
            '<b>一句提醒</b>：友好不等于随便——时间、数字、承诺要一字不差。',
        ]),
        region('英国 United Kingdom', 'Region Card · 英国', [
            '<b>节奏</b>：礼貌缓冲多，邮件短而含蓄；不轻易说 no。',
            '<b>决策</b>：采购与流程并重，常用「regretfully / I\'m afraid」传递拒绝。',
            '<b>偏好</b>：understatement（轻描淡写）、请对方先表态、先邮件后电话。',
            '<b>一句提醒</b>：<span class="en">That\'s an interesting approach.</span> 多半不是称赞。',
        ]),
        region('南欧 Southern Europe', 'Region Card · 意大利 / 西班牙 / 葡萄牙', [
            '<b>节奏</b>：关系与信任先行，见面先聊人；时间弹性较大。',
            '<b>决策</b>：老板/家族色彩较浓，个人关系与信任很关键。',
            '<b>偏好</b>：热情、寒暄、头衔（<span class="en">Dott. / Ing. / Sr.</span>）；口头承诺热情，但未必等于书面。',
            '<b>一句提醒</b>：先谈关系，但所有约定仍要落纸——对方也认这一点。',
        ]),
    ], 2))
    secs.append(h2('compare', '02', '一表对照：同样一句话，四种接法') + table(['看什么', '德国', '美国', '英国', '南欧'], [
        ['<b>第一封</b>', '直接说事，带规格和时间', '先结论，再给两点理由', '先礼貌，再给一点背景', '先自我介绍与来意，语气放软'],
        ['<b>称呼</b>', '<span class="en">Dear Frau Weber</span>', '<span class="en">Hi Anna</span> 常见', '<span class="en">Dear Ms Weber</span> 起步', '头衔 + 姓（<span class="en">Dott. Rossi</span>）'],
        ['<b>数字与日期</b>', '越精确越好，写清公差', '写清单位与截止日', '写清但不夸张', '写清，口头再确认一次'],
        ['<b>拒绝的表达</b>', '直接说明原因', '直接但友善：<span class="en">We\'ll pass for now</span>', '<span class="en">I\'m afraid that may be difficult</span>', '<span class="en">Maybe another time</span>，需追问下一步'],
    ]))
    secs.append(h2('practical', '03', '三项实务：称呼、长度、时间') + steps([
        ('称呼', '德国 <span class="en">Herr/Frau + 姓</span>；美国第二次起可 <span class="en">Hi + 名</span>；英国保持 <span class="en">Mr/Ms + 姓</span> 到对方说 <span class="en">Please call me…</span>；南欧带头衔。拿不准就用 <span class="en">Dear Ms Weber</span>——这不是生分，是安全。'),
        ('长度', '美国客户：5 行以内 + 结论；德国客户：可以长，但要有条理（编号、参数、日期）；英国客户：短但要把礼貌放进去；南欧客户：可以多一句人情，但别压过正事。一封邮件要同时给美国和德国同事看？结论先行，细节放下——两边都吃这套。'),
        ('时间', '别在对方假期前发「紧急」请求；欧洲客户 8 月常见夏休，12 月下旬到 1 月初是圣诞假期；跨大西洋通话优先对方上午。把「urgent」换成 <span class="en">by Friday so it doesn\'t run into your holiday</span>——对方反而会认真看。'),
    ]))
    secs.append(h2('case', '04', '案例：英式保留意见怎么接') + case('「That\'s interesting」之后',
        '你给英国客户推荐了一次性换成 40W 的方案，对方回：「That\'s an interesting approach. We\'ll see how our current stock goes first.」',
        '<span class="en">Great, so I\'ll send the order confirmation for 40W then!</span>',
        '<span class="en">Understood — it makes sense to run down current stock first. Would it be useful if I sent a one-page comparison for the next review, so you have options when the reorder comes up?</span>',
        '对方用 understatement 表达「先不急」。顺着「先清库存」这个真实理由，把请求改成<strong>下一次可选项</strong>，比硬推更能留下门。'))
    secs.append(h2('traps', '05', '三个别想当然') + table(['别以为', '实际', '改成'], [
        ['<b>美国客户说 <span class="en">Looks great!</span>，订单稳了</b>', '礼貌性的好印象，未必是批准', '补一句：<span class="en">Would a PO by Friday work, or is there anything else your team needs?</span>'],
        ['<b>德国客户不寒暄 = 对我不满</b>', '多半只是任务导向', '不用追着套近乎；把参数、日期与确认写清就是尊重'],
        ['<b>南欧客户说 <span class="en">No problem, my friend!</span> = 已确认</b>', '热情的应答 ≠ 书面承诺', '发一封三行的确认邮件：数量、价格、交期、付款；请对方回 OK'],
    ]))
    secs.append(h2('tip', '06', '一句提醒') + callout('tip', '同一个国家也有不同公司', '德国初创和德国百年制造、美国东海岸和西海岸、英国伦敦金融城和北部工厂——差别可能不比跨国小。区域卡片只决定你的<strong>第一句</strong>；之后看人，不看国籍。'))
    T.module_page(CFG, 'west', title='跨文化区域画像 A：德国、美国、英国、南欧 · 外贸英语学习站',
        desc='欧美跨文化商业习惯：德国精确与流程、美国直接与快节奏、英国含蓄与 understatement、南欧关系先行；四张区域卡、对照表、称呼与时间实务、案例。',
        eyebrow='模块 02 · 跨文化沟通', h1='欧美：区域画像 A', toc=toc, secs=secs,
        lead='同样说「交期提前两周」，德国客户要你的<strong>确切日期</strong>，美国客户要你的<strong>结论和理由</strong>，英国客户需要你<strong>留点余地</strong>，南欧客户则先看你是不是「够意思」。四张卡各记四件事：节奏、决策链、偏好、一个提醒。',
        prev=('/culture/dimensions', '三个维度'), next_=('/culture/asia-mena', '区域画像 B'))


# =====================================================================  M3 更多地区
def build_asiamena():
    toc = [('cards', '六张区域卡'), ('compare', '一表对照'), ('do', '该做与别做'), ('cases', '2 组案例'), ('tip', '一句提醒')]
    secs = []
    secs.append(h2('cards', '01', '六张区域卡：海湾、东南亚、拉美、日韩、印度、非洲') + regs([
        region('海湾 GCC', 'Region Card · 阿联酋 / 沙特 / 卡塔尔等', [
            '<b>节奏</b>：先建立信任与关系；周日至周四工作，周五周六周末；斋月节奏更慢。',
            '<b>决策</b>：老板/家族与中间人影响力大，层层引荐很重要。',
            '<b>偏好</b>：礼貌与面子至上；英语通用；阿拉伯语问候句很加分；<span class="en">insha\'Allah</span> 表达意愿。',
            '<b>一句提醒</b>：把「意向」变「日期」：<span class="en">Could we agree on a date for this step?</span>',
        ]),
        region('东南亚 ASEAN', 'Region Card · 新 / 马 / 泰 / 越 / 印尼', [
            '<b>节奏</b>：温和、重视关系与和谐，避免正面冲突；事情通常推得不快。',
            '<b>决策</b>：层级清楚，华人商圈重关系；越/泰/印尼常需多层级确认。',
            '<b>偏好</b>：间接表达，<span class="en">We will consider</span> 可能是不；WhatsApp / LINE 常用。',
            '<b>一句提醒</b>：别在群里公开施压；私下问「下一步」比催进度有效。',
        ]),
        region('拉美 LatAm', 'Region Card · 巴西 / 墨西哥 / 哥伦比亚等', [
            '<b>节奏</b>：关系先行，时间弹性大；见面与电话比邮件有效。',
            '<b>决策</b>：老板拍板、个人信任决定速度；家族/朋友关系网重要。',
            '<b>偏好</b>：热情、寒暄长、WhatsApp 极常用；葡语/西语问候加分。',
            '<b>一句提醒</b>：邮件三天不回就换 WhatsApp，但要先自报、用问候开场。',
        ]),
        region('日韩 Japan & Korea', 'Region Card · 日本 / 韩国', [
            '<b>节奏</b>：慢而稳；日本重视事前沟通（根回し）与内部共识。',
            '<b>决策</b>：集体决策、层级分明；部长/课长等职级影响大。',
            '<b>偏好</b>：敬语、名片刻意、不直接拒绝；韩国更快节奏但重辈分。',
            '<b>一句提醒</b>：给足时间，问流程与下一步，不催结论；催是失礼。',
        ]),
        region('印度 India', 'Region Card · 印度', [
            '<b>节奏</b>：快问快答、多轮谈判；英语流利，信息密度高。',
            '<b>决策</b>：老板 + 采购 + 技术多方，常轮流来问同样的问题。',
            '<b>偏好</b>：价格敏感、常问最低价；规格确认要写清；WhatsApp 常见。',
            '<b>一句提醒</b>：不急着降价，先给条件（数量/付款/交期）；每次承诺都写邮件。',
        ]),
        region('非洲 Africa', 'Region Card · 尼日利亚 / 肯尼亚 / 南非等', [
            '<b>节奏</b>：关系先行、耐心；物流与时间变数较多。',
            '<b>决策</b>：老板/家族/政府关系影响大，中间人常见。',
            '<b>偏好</b>：正式书面 + WhatsApp 并用；重信任与长期关系；英语多通用。',
            '<b>一句提醒</b>：核实公司与付款主体，先小单；不合理请求不一口回绝，给替代。',
        ]),
    ], 2))
    secs.append(h2('compare', '02', '一表对照：节奏、决策链、偏好、常用工具') + table(['地区', '节奏', '决策链', '沟通偏好', '常用工具'], [
        ['<b>海湾</b>', '慢热，斋月更慢', '老板 / 家族 + 中间人', '礼貌、面子、间接', 'WhatsApp / 电话 / 见面'],
        ['<b>东南亚</b>', '温和、不催', '层级 + 华人关系网', '间接、和谐、少冲突', 'WhatsApp / LINE / 邮件'],
        ['<b>拉美</b>', '弹性、关系先行', '老板 / 家族 / 朋友', '热情、寒暄、口头快', 'WhatsApp / 电话'],
        ['<b>日韩</b>', '慢、要共识', '集体 / 职级', '敬语、不直接拒绝', '邮件 + 会面/名片'],
        ['<b>印度</b>', '快、多轮', '老板 + 采购 + 技术', '直接、砍价、语速快', '电话 / WhatsApp / 邮件'],
        ['<b>非洲</b>', '看项目、变数大', '老板 / 家族 / 政府关系', '正式 + 信任并重', '邮件 + WhatsApp'],
    ]))
    secs.append(h2('do', '03', '该做与别做') + table(['该做', '别做'], [
        ['先问「下一步是谁、什么时候」', '在群里公开点名催某个人'],
        ['按对方日历排期（周五/周六休假、斋月、节假日）', '按自己的周五下午发「紧急」邮件'],
        ['给二选一与条件型让步（量、付款、交期）', '一上来就给最低价；把砍价当不尊重'],
        ['重要承诺发确认邮件，请对方回一句 OK', '只靠口头或语音消息定数量与日期'],
        ['找中间人或本地代理引荐', '第一次就群发所有联系人、要求对方转老板'],
    ]))
    secs.append(h2('cases', '04', '两组案例：中东的「insha\'Allah」与日本的「内部考虑」') + case('海湾客户：Insha\'Allah 之后',
        '迪拜客户在电话里说：「The payment will be transferred next week, insha\'Allah.」你回了一封「Great, thanks!」就开始排产。',
        '<span class="en">Great, thanks!</span>（把意愿当成到账日期）',
        '<span class="en">Thank you. To let our finance team plan, could we agree on a date for the transfer — and should I send the bank details again today?</span>',
        '把「意愿」变成「日期 + 凭证」是跨文化里最实用的一个动作；姿态放低、请求具体，对方不觉得被冒犯。') + case('日本客户：内部考虑之后',
        '东京客户看完报价说：「We need to consider this internally.」你一周内连发三封追问，对方不再回复。',
        '连续三封「Any update?」施压',
        '<span class="en">Thank you. May I ask what the next step is in your process, and who on your team should I send the technical data to? I will follow up on 15 May if I have not heard.</span>',
        '日方的「考虑」往往是真的要走内部流程（根回し）。给时间、给材料、给一个下次跟进的日期，比催进度更能推进。'))
    secs.append(h2('tip', '05', '一句提醒') + callout('tip', '别把「慢」当「不想做」', '很多「慢」来自决策链长，不是意向低。你的动作是：把<strong>下一步、负责人、时间</strong>问清，再按对方节奏等。催到对方回避，只会更慢。'))
    T.module_page(CFG, 'asia-mena', title='跨文化区域画像 B：海湾、东南亚、拉美、日韩、印度、非洲 · 外贸英语学习站',
        desc='中东（海湾）、东南亚、拉美、日韩、印度、非洲的商业文化与沟通习惯：六张区域卡、一表对照、该做与别做、2 组案例。',
        eyebrow='模块 03 · 跨文化沟通', h1='区域画像 B：更多地区', toc=toc, secs=secs,
        lead='欧美之外的市场，决策更靠<strong>关系与中间人</strong>，节奏更受<strong>宗教与层级</strong>影响。六张卡各记节奏、决策链、沟通偏好与一句提醒；配一表对照，方便出差前五分钟过一眼。',
        prev=('/culture/west', '欧美'), next_=('/culture/holidays', '节日与工作周'))


# =====================================================================  M4 节日与工作周
def build_holidays():
    toc = [('workweek', '工作周与周末'), ('ramadan', '斋月与开斋节'), ('lunar', '农历新年与黄金周'), ('others', '排灯节 · 圣诞 · 复活节'), ('send', '什么时候发信'), ('case', '案例'), ('tip', '一句提醒')]
    secs = []
    secs.append(h2('workweek', '01', '工作周与周末：先看对方哪两天休息') + table(['地区', '工作周', '周末', '注意'], [
        ['<b>海湾（沙特、阿联酋等）</b>', '周日至周四', '周五、周六', '斋月期间工时缩短；周五尽量不发工作邮件'],
        ['<b>以色列</b>', '周日至周四（部分周五半日）', '周五、周六', '犹太节日按犹太历，日落到日落'],
        ['<b>埃及 / 部分中东国家</b>', '周日至周四或周六至周四', '周五、周六', '各公司不同，先问清'],
        ['<b>印度</b>', '周一至周五（部分周六）', '周六、周日（部分周六上班）', '银行与政府部门周末不进件'],
        ['<b>中国大陆</b>', '周一至周五', '周末', '春节、国庆前后有调休上班日；工厂提前放假'],
        ['<b>拉美</b>', '周一至周五（部分周六半日）', '周日', '公共假期多且分散；圣周全国停摆'],
    ]))
    secs.append(h2('ramadan', '02', '斋月与开斋节：节奏要放慢，姿态要放低') + table(['项目', '说明'], [
        ['<b>2026 年日期</b>', '斋月约 2 月 18 日 – 3 月 19 日；开斋节（Eid al-Fitr）约 3 月 20 日；宰牲节（Eid al-Adha）约 5 月 27 日（以当地月相公告为准）'],
        ['<b>2027 年日期</b>', '斋月约 2 月 8 日 – 3 月 9 日；开斋节约 3 月 10 日；宰牲节约 5 月 17 日（估计，仅供参考）'],
        ['<b>工作节奏</b>', '白天禁食，工时普遍缩短、下午较空；开斋节前后 3–5 天多地放假'],
        ['<b>沟通注意</b>', '不在白天约商务午餐；不催「为什么下午才回」；会议避开日落前后；语气更礼貌、更有耐心'],
        ['<b>可以说的</b>', '<span class="en">Ramadan Mubarak / Ramadan Kareem. I know the schedule is different this month — should we move our call to the morning after Eid?</span>'],
    ]))
    secs.append(h2('lunar', '03', '农历新年、黄金周与工厂排期') + table(['节点', '2026 / 2027 日期', '影响', '你该提前多久'], [
        ['<b>农历新年</b>', '2026-02-17；2027-02-06', '工厂通常放假 2–4 周；节前 2–3 周开始停产、节后复工慢', '提前 4–6 周通知截单与排产；提前 3 周停止接急单'],
        ['<b>国庆黄金周</b>', '每年 10 月 1–7 日', '工厂 5–7 天假，前后调休', '提前 2–3 周排期；节前别承诺发货'],
        ['<b>劳动节小长假</b>', '每年 5 月 1 日前后', '1–3 天，调休', '提前 1 周排期'],
        ['<b>发信时机</b>', '节前 10 天', '客户知道你在放假，比临近才说可信', '写清放假起止 + 紧急联系人 + 复工日期'],
    ]))
    secs.append(h2('others', '04', '排灯节、圣诞与复活节：西方与印度的大停摆') + table(['节日', '2026 / 2027 日期', '地区', '注意'], [
        ['<b>排灯节 Diwali</b>', '2026-11-08；2027-10-29', '印度（及南亚）', '全国性大节，前后一周效率低；问候可附一句，不推产品'],
        ['<b>胡里节 Holi</b>', '2026-03-03/04；2027-03-22', '印度北部', '2–3 天，物流受影响'],
        ['<b>圣诞与新年</b>', '12-25；12 月中旬 – 1 月初', '欧洲、北美、澳洲等', '西方法定假期集中：12 月中到 1 月初，很多公司停工 1–2 周'],
        ['<b>复活节</b>', '2026: 耶稣受难日 4-3、复活节 4-6；2027: 3-26 / 3-29', '欧洲、拉美、澳洲', '圣周（Semana Santa）在拉美多为整周假期'],
        ['<b>美国感恩节</b>', '11 月第四个周四（2026-11-26）', '美国', '当天及次日基本无人办公'],
    ]))
    secs.append(h2('send', '05', '什么时候发信与约访') + steps([
        ('周一上午', '对方在清收件箱；你的邮件容易被埋在第一波。重要邮件选周二至周四上午。'),
        ('周五下午', '海湾周五休息；欧美周五下午发重要事项，等于等周一。催事别选周五。'),
        ('节前一周', '只发确认与安排，不发新需求。节后第一周，对方在补课，回复慢是正常。'),
        ('当地时间早上 8–10 点', '邮件刚好在收件箱上方；别用你的时间直接换算「周一上午」。'),
    ]) + callout('tip', '放假通知怎么写', '<span class="en">Our factory will be closed for the Lunar New Year from 12 to 25 February. For anything urgent, please message me on WhatsApp; we will resume production on 26 February and confirm your current order status by 28 February.</span>'))
    secs.append(h2('case', '06', '案例：斋月里的催货邮件') + case('斋月下午没人回',
        '阿联酋客户斋月期间一个下午没回邮件，你当天晚上连发两封，还在第二封抄送了对方老板。',
        '「Why no reply? We need the confirmation today.」+ 抄送老板',
        '<span class="en">Ramadan Kareem. I know the working hours are shorter this month — could we speak tomorrow at 10:00 your time? I only need five minutes to confirm the loading date.</span>',
        '斋月不是「不回你的工作」，是作息变了；抄送对方老板更会被视为不给面子。放低姿态、顺着对方的时间约，比催更快拿到答案。'))
    secs.append(h2('tip', '07', '一句提醒') + callout('tip', '日期是估算的', '斋月、开斋节、排灯节等按当地月相或宗教历法确定，每年相差约 10 天。具体日期以当地公告为准；排期时留出缓冲，不要在节日前一天发「急」。'))
    T.module_page(CFG, 'holidays', title='节日、宗教与工作周：斋月、农历新年、排灯节、圣诞 · 外贸英语学习站',
        desc='跨文化商务的日历：海湾工作周与周末、斋月与开斋节、农历新年与黄金周、排灯节、圣诞与复活节；什么时候发信、约访与催事，附案例。',
        eyebrow='模块 04 · 跨文化沟通', h1='节日、宗教与工作周', toc=toc, secs=secs,
        lead='你的交期和催款节奏，要放在<strong>对方的日历</strong>上看：海湾周五周六休息，斋月下午基本没人，农历新年前两周工厂陆续停，西方 12 月中到 1 月初是整段假期。这份日历不教风俗，只帮你在对的时间发对的话。',
        prev=('/culture/asia-mena', '区域画像 B'), next_=('/culture/negotiation', '谈判与决策链'))


# =====================================================================  M5 谈判与决策链
def build_negotiation():
    toc = [('who', '谁拍板'), ('price', '价格文化'), ('promise', '承诺方式'), ('silence', '沉默与节奏'), ('case', '案例'), ('tip', '谈判前 4 问')]
    secs = []
    secs.append(h2('who', '01', '谁拍板：找到那张椅子，比报价更重要') + table(['地区 / 场景', '谁真正拍板', '你要做什么'], [
        ['<b>美国</b>', '授权明确的采购 / 负责人', '直接给对方决定所需的信息与日期'],
        ['<b>德国</b>', '按流程与职责：工程 / 质量 / 采购各自把关', '把数据、认证、公差备好；别指望一个人拍板'],
        ['<b>日本</b>', '集体共识（根回し），部长/课长推动', '给材料、给时间；问「下一步流程」'],
        ['<b>海湾</b>', '老板 / 家族；中间人引荐很关键', '尊重层级，找对中间人；给对方内部转呈的材料'],
        ['<b>印度</b>', '老板拍板，采购/技术多方比价', '准备多轮问答；统一报价口径，写清规格'],
        ['<b>拉美 / 非洲</b>', '老板 / 家族 / 关系网', '先建立信任；先小单，再放大'],
    ]))
    secs.append(h2('price', '02', '价格文化：砍价不等于不尊重') + table(['对方表现', '别做', '可以做'], [
        ['<b>第一轮就砍 20%</b>', '立刻降 10% 或翻脸', '问基准：<span class="en">Compared with what — another quote, or your target budget?</span>；给条件（量/付款/交期）'],
        ['<b>多轮压价、反复询价</b>', '每轮降一点直到见底', '一次把台阶给足：<span class="en">This is our best price for 1,000 pcs; for 3,000 pcs we can look at USD 11.60.</span>'],
        ['<b>直接说太贵</b>', '辩解「一分钱一分货」', '拆价值：认证、交期、质保；再给一个可选的简化配置'],
        ['<b>沉默，不还价</b>', '以为对方放弃了', '给对方一个不丢面子的台阶：<span class="en">If it is the budget, we could start with 300 pcs.</span>'],
    ]))
    secs.append(h2('promise', '03', '承诺方式：哪些话不能当合同') + table(['对方说', '常见含义', '你该怎么记录'], [
        ['<span class="en">Insha\'Allah</span>', '表达意愿与善意，不等于日期', '再确认日期与凭证：<span class="en">Could we agree on a date for this step?</span>'],
        ['<span class="en">We will consider it.</span>', '需要内部讨论，或婉拒', '问下一步与时间，按对方给的时间跟进'],
        ['<span class="en">No problem, my friend.</span>', '热情、愿意帮忙；细节未定', '回复三行确认：数量、价格、交期、付款'],
        ['<span class="en">Yes, yes, sure.</span>（快速连答）', '可能是礼貌，不一定已听清细节', '用复述句确认：<span class="en">Let me read that back…</span>'],
        ['<span class="en">We are very interested.</span>', '兴趣 ≠ 决定', '问一个具体动作：<span class="en">Would a sample by Friday help you evaluate?</span>'],
    ]) + callout('tip', '一条铁律', '任何文化里，<strong>口头承诺都不是合同</strong>。差别只在：有的文化觉得写下来是认真，有的觉得写下来是不信任。前者顺势发确认邮件，后者用「方便财务/排产」作理由发确认邮件。'))
    secs.append(h2('silence', '04', '沉默与节奏：别急着填补空白') + steps([
        ('日本 / 韩国客户沉默', '多半在思考或需请示，不是不满。别连珠炮追问；留出 5–10 秒，或者改用书面问。'),
        ('德国客户直接质疑参数', '不是针对你个人，是他们的工作方式。给数据、给报告、给测试条件，不写「you are wrong」。'),
        ('美国客户要「bottom line」', '先给结论与数字，再讲原因；别按顺序铺垫三分钟。'),
        ('海湾 / 印度客户反复确认', '关系与信任在累积；每一次都要一致回答，别这次说 A、下次说 B。'),
        ('对方在等你先说数字', '很多谈判里，先开价的一方先定锚点。若对方让你先报价：基于成本与替代方案给区间 + 条件。'),
    ]))
    secs.append(h2('case', '05', '案例：印度客户第五轮压价') + case('第五轮：「Your price is still too high」',
        '印度客户已经第五轮要求降价，你在电话里松口：「OK, we can do 8% less.」对方立刻说会再考虑，然后没有下文。',
        '<span class="en">OK, we can do 8% less.</span>（无条件的让步）',
        '<span class="en">I hear you on price. I can get closer to your target if we move the volume to 3,000 pcs and the payment to 50% deposit — would that work for your buyer?</span>',
        '无条件降价会让每一轮砍价都变成新起点。把让步和条件绑在一起，对方要么接受条件，要么知道已到边界。'))
    secs.append(h2('tip', '06', '谈判前 4 问') + callout('tip', '坐下前先答', '① 对方真正拍板的是谁？② 我们能给的条件型让步有哪些（量、付款、交期、规格）？③ 我们的底线是什么、谁来记？④ 如果谈不成，下次联系的礼貌说法是什么？'))
    T.module_page(CFG, 'negotiation', title='谈判风格与决策链：谁拍板、价格文化、承诺与沉默 · 外贸英语学习站',
        desc='跨文化谈判风格与决策链：各地区谁拍板、砍价与让步的条件化、口头承诺如何落纸、沉默与节奏的含义，附印度压价案例与谈判前 4 问。',
        eyebrow='模块 05 · 跨文化沟通', h1='谈判风格与决策链', toc=toc, secs=secs,
        lead='谈判里真正决定结果的，往往不是口才，而是三个问题：<strong>谁拍板、让步换什么、口头承诺怎么落纸</strong>。同一个「太贵了」，在不同文化里分别是砍价、质疑价值、或等你给台阶——先判断是哪一种，再决定说什么。',
        prev=('/culture/holidays', '节日与工作周'), next_=('/culture/conflict', '冲突与面子'))


# =====================================================================  M6 冲突与面子
def build_conflict():
    toc = [('face', '面子是什么'), ('refuse', '四种不伤关系的「不」'), ('correct', '纠错与向上沟通'), ('tone', '语气与标点'), ('case', '案例'), ('tip', '写前 3 问')]
    secs = []
    secs.append(h2('face', '01', '面子：让错误留在事上，不落到人上') + table(['场景', '别做', '可以做'], [
        ['<b>会议上对方说错数字</b>', '当场纠正：「That\'s wrong.」', '会后私下：<span class="en">I noticed one number differed from our data — I have sent the figures in case it helps.</span>'],
        ['<b>要向团队指出问题</b>', '在群里点名批评', '先肯定事，再说事实与影响：<span class="en">The shipment was held up by 2 pcs — could we walk through the packing check so it does not recur?</span>'],
        ['<b>对方拒绝得很直接</b>', '当成不尊重、立刻顶回去', '就事论事回应，给台阶：<span class="en">I understand. Let me share what we can do differently next time.</span>'],
        ['<b>自己错了</b>', '找借口「可能是系统」', '承认 + 影响 + 补救：<span class="en">That was my mistake — it delayed your clearance by two days. We have fixed it and will cover the storage cost.</span>'],
    ]))
    secs.append(h2('refuse', '02', '四种不伤关系的「不」') + table(['说法', '例句', '适用'], [
        ['<b>缓语式</b>', '<span class="en">That may be difficult for us.</span>', '英国式 / 对上级或客户'],
        ['<b>条件式</b>', '<span class="en">We could do that if we move the volume to 2,000 pcs.</span>', '谈判中，换条件而非拒绝'],
        ['<b>替代式</b>', '<span class="en">We can\'t meet 20 May, but we can ship 500 pcs on 15 May and the balance by 27 May.</span>', '交期/规格无法满足时'],
        ['<b>时间式</b>', '<span class="en">Let me check with the team and come back to you by Friday.</span>', '需要请示或缓和当场压力'],
    ]) + callout('warn', '别滥用「会考虑」', '「We will consider」用多了，对方会认为你没有决定权或不愿表态。<strong>拒绝后带一个替代方案或下次时间</strong>，才是真留门。'))
    secs.append(h2('correct', '03', '纠错与向上沟通：先事实，后请求') + steps([
        ('对客户纠错', '用「核对」代替「纠错」：<span class="en">Just to make sure we have the same numbers — I have 998 pcs on my side.</span>'),
        ('对同事纠错', '私下 + 具体 + 下一步：<span class="en">I think there are 2 pcs missing in the count. Should I send you the packing record?</span>'),
        ('向上汇报问题', '先结论，再影响与方案：<span class="en">We need your call on X. Two options: A with risk …, or B with cost …. I recommend B.</span>'),
        ('向上说「不行」', '不直接说 no，给约束与选项：<span class="en">We can meet the date only if we shift the spec to 4000K — should we check with the client?</span>'),
    ]))
    secs.append(h2('tone', '04', '邮件与消息里的语气与标点') + table(['写法', '在不同文化里可能被读成', '建议'], [
        ['<b>全大写或 <span class="en">!!!</span></b>', '生气 / 吼', '正式邮件不用感叹号与全大写；需要强调用加粗或单独一段'],
        ['<b><span class="en">OK.</span> / <span class="en">Noted.</span></b>', '冷淡、不耐烦', '加一句上下文：<span class="en">Noted — I\'ll confirm the date by Thursday.</span>'],
        ['<b><span class="en">Understood.</span></b>', '正式但偏冷', '对上级/客户合适；对熟悉同事换 <span class="en">Got it, thanks.</span>'],
        ['<b>连续短消息 / 语音轰炸</b>', '催促、不给人台阶', '一条消息说清楚；WhatsApp 语音前先文字问「Can I send a voice note?」'],
        ['<b>Emoji、表情包</b>', '友好，也可能嫌不正式', '对老客户可用轻表情；初次或对日本/德国客户保持文字'],
        ['<b><span class="en">Hi</span> 直接接要求</b>', '在德国/日本显得没头没尾', '称呼 + 一句来意 + 请求；<span class="en">Dear Mr Weber, I\'m writing about…</span>'],
    ]))
    secs.append(h2('case', '05', '案例：当着客户面纠正同事') + case('视频会议里的临场纠错',
        '给英国客户做线上方案会，你同事把 MOQ 说成了 200 件（实际 500）。你当场打断：「No, that\'s wrong — our MOQ is 500.」',
        '<span class="en">No, that\'s wrong — our MOQ is 500.</span>（公开纠错）',
        '<span class="en">Just to add to that — our standard MOQ is 500 pcs, though we can look at smaller trial orders case by case. I\'ll send the exact figures in the summary.</span>',
        '公开场合否掉同事，会让客户怀疑团队掌控力；用「补充」而不是「纠正」，会后私下对齐。'))
    secs.append(h2('tip', '06', '写前 3 问') + callout('tip', '30 秒自检', '① 这句话如果被截图转发，会不会让谁下不来台？② 对方需要做的动作明确吗（谁、做什么、什么时候）？③ 我的「不」或「问题」，旁边有没有给替代或下一步？'))
    T.module_page(CFG, 'conflict', title='冲突、面子与向上沟通：拒绝、纠错与语气 · 外贸英语学习站',
        desc='跨文化冲突与面子：对海外客户与外籍同事的委婉处理、四种不伤关系的拒绝、纠错与向上汇报句式、邮件与消息的语气标点，附案例。',
        eyebrow='模块 06 · 跨文化沟通', h1='冲突、面子与向上沟通', toc=toc, secs=secs,
        lead='跨文化里真正让人吃亏的，常常不是语法，而是<strong>让谁下不来台</strong>。这一页只练三件事：把「不」说成有替代的拒绝；把「你错了」说成核对；把问题说成事实、影响与方案。面子护住了，事才谈得下去。',
        prev=('/culture/negotiation', '谈判与决策链'), next_=('/culture/calendar', '节日日历'))


# =====================================================================  节日日历
CAL = [
    ('1 月', '1 日；1–3 日', '元旦（多国）；日本「三が日」', '欧美、日本、中国', '元旦当周多数地方不在线；1 月 2 日起陆续恢复。中国春节日程开始排期'),
    ('2 月', '17 日（2026）；6 日（2027）', '农历新年（春节）', '中国、新加坡、马来西亚、越南等', '节前 4–6 周通知截单；节前 2 周起不接急单'),
    ('2–3 月', '约 2/18–3/19（2026）；约 2/8–3/9（2027）', '斋月 Ramadan', '海湾、北非、东南亚（印尼/马来）', '工时缩短、不约白天午餐；发信放慢、语气更礼貌；3 月 20 日左右开斋节'),
    ('3 月', '3–4 日（2026）；22 日（2027）', '胡里节 Holi', '印度（尤其北部）', '2–3 天物流与办公受影响'),
    ('3–4 月', '2026: 受难日 4/3、复活节 4/6；2027: 3/26、3/29', '复活节与圣周 Semana Santa', '欧洲、拉美、澳洲', '拉美圣周整周假期；欧洲复活节前后一周半速运转'),
    ('5 月', '1 日前后', '劳动节（多国）；日本黄金周 4/29–5/5', '中国、日本、欧洲、拉美', '中国工厂 1–3 天；日本黄金周全国性长假，4 月末–5 月初不排会'),
    ('5 月', '约 27 日（2026）；约 17 日（2027）', '宰牲节 Eid al-Adha', '海湾、北非、东南亚部分', '3–5 天假期；出货与回款顺延'),
    ('6–8 月', '7–8 月', '夏休 / 暑假（欧洲）', '德国、法国、意大利、北欧', '8 月大量关键人休假；提前问「谁在岗」与「什么时候回来」'),
    ('9 月', '—', '返校季 / 无大节，采购旺季启动', '多数市场', '9 月适合重启跟进与预约下半年例会'),
    ('10 月', '1–7 日', '中国国庆黄金周', '中国大陆（含供应链）', '提前 2–3 周排期；节前不承诺发货'),
    ('10–11 月', '约 10/29（2027）/ 11/8（2026）', '排灯节 Diwali', '印度、尼泊尔等', '前后一周效率低；送礼/问候时机，不推新品'),
    ('11 月', '11 月第四个周四（2026-11-26）', '美国感恩节', '美国', '当天与次日基本无人办公；黑五/网一订单季'),
    ('12 月', '25 日；12 月中旬–1 月初', '圣诞与新年假期', '欧美、澳洲、拉美等', '12 月中起进入假期；节前一周只做确认与安排，不发起新需求'),
]


def build_calendar():
    toc = [('cal', '全年节日与节点'), ('rules', '使用日历 4 条'), ('tip', '一句提醒')]
    rows = [['<b>%s</b>' % m, d, ev, who, act] for m, d, ev, who, act in CAL]
    secs = [h2('cal', '01', '全年节日与节点：按月排期') + table(['月份', '日期（2026 / 2027）', '节日 / 节点', '影响地区', '发信与约访建议'], rows),
            h2('rules', '02', '使用日历 4 条') + steps([
                ('先问「谁在岗」', '别问「你们放假吗」，问：<span class="en">Who will be covering purchasing and operations over the holiday period, and until what date?</span>'),
                ('提前量', '给工厂的排期提前 4–6 周（春节），给客户的假期通知提前 10 天。'),
                ('假期里发什么', '只发确认与安排、紧急联系人；不发新需求与催款。节前一周不约新会议。'),
                ('接上对方回来', '假期后第一周不催；给一条有用信息（新品、价格窗口、行业新规）再重启。'),
            ]),
            h2('tip', '03', '一句提醒') + callout('tip', '日期是估算的', '斋月、开斋节、排灯节等按当地月相或宗教历法确定，每年相差约 10 天；具体日期以当地公告为准。表中日期为 2026–2027 年常见估计，用于排期参考。')]
    T.module_page(CFG, 'calendar', title='跨文化节日日历：斋月、农历新年、排灯节、圣诞排期 · 外贸英语学习站',
        desc='外贸排期用的全年节日日历：公历 12 个月，覆盖元旦、农历新年、斋月与开斋节、复活节、劳动节与日本黄金周、宰牲节、欧洲夏休、中国国庆、排灯节、美国感恩节与圣诞；附使用 4 条。',
        eyebrow='跨文化沟通 · 节日日历', h1='节日日历：按月排期', toc=toc, secs=secs,
        lead='一张按月排的跨国日历：<strong>什么时候放假、什么时候没人回邮件、提前多久排产</strong>。覆盖元旦、农历新年、斋月与开斋节、复活节与圣周、劳动节与黄金周、宰牲节、欧洲夏休、中国国庆、排灯节、美国感恩节与圣诞假期；配四条使用规则。',
        prev=('/culture/conflict', '冲突与面子'), next_=('/culture/phrases', '50 条分寸句式'))


# =====================================================================  句式
def build_phrases():
    groups = [
        ('directness', '分寸三档 · Tone', [
            ('Your price is above the budget we set for this project.', '贵方价格略高于我们为这个项目定的预算。', '委婉'),
            ('Our target is below this level.', '我们的目标价低于这个水平。', '中性'),
            ('Your price is too high.', '你们价格太高了。', '直接'),
            ('Would it be possible to look at an earlier date, say 20 May?', '能否看看更早的日期，比如 5 月 20 日？', '委婉'),
            ('Could you pull the delivery forward to 20 May?', '能否把交期提前到 5 月 20 日？', '中性'),
            ('We need it sooner.', '我们需要更快到货。', '直接'),
            ('That may be difficult for us — could we look at an alternative?', '这对我们可能有困难——可以看看替代方案吗？', '委婉'),
            ('We can\'t offer that at this volume.', '这个量我们给不了那个条件。', '中性'),
            ('No, we can\'t do that.', '不，这我们做不到。', '直接'),
            ('Just to make sure we have the same numbers — I have 998 pcs on my side.', '为确保数字一致——我这边是 998 件。', '委婉'),
        ]),
        ('regions', '区域分寸 · Regions', [
            ('I will check with production and confirm by 17:00 CET today.', '我向生产确认，今天欧洲中部时间 17 点前答复。', '中性'),
            ('Would a PO by Friday work, or is there anything else your team needs?', '周五前给采购订单可以吗，还是团队还需要别的？', '中性'),
            ('That is an interesting approach — would you prefer a different option?', '这个思路有意思——您是否更倾向别的方案？', '委婉'),
            ('That may be difficult, but let me see what we can do for you.', '这可能有点难，但让我看看能为您做些什么。', '委婉'),
            ('We will consider it — may I ask what the next step would be?', '我们会考虑——请问下一步流程是什么？', '委婉'),
            ('Could we agree on a date for this step, so both teams can plan?', '我们能否定个日期，方便双方团队安排？', '中性'),
            ('May I ask what the next step is in your process, and who should I send the data to?', '请问贵司流程的下一步是什么，资料应发给谁？', '委婉'),
            ('What matters most — price, lead time, or flexibility?', '最看重哪一点——价格、交期还是灵活度？', '中性'),
            ('I can get closer to your target if we move the volume to 3,000 pcs.', '如果数量提到 3,000 件，我可以更接近您的目标价。', '中性'),
            ('What we can commit to is delivery by 20 May — does that help?', '我们能承诺的最早是 5 月 20 日交货——这样可行吗？', '委婉'),
        ]),
        ('festivals', '节日与排期 · Festivals', [
            ('Ramadan Kareem. Should we move our call to the morning after Eid?', '斋月吉庆。我们的通话是否改到开斋节后的上午？', '友好'),
            ('I know the working hours are shorter this month — could we speak at 10:00 your time?', '我知道这个月工时较短——能否按你当地时间 10 点通话？', '委婉'),
            ('Eid Mubarak to you and your family.', '祝您与家人开斋节吉庆。', '友好'),
            ('Happy Diwali to you and your team.', '祝您与团队排灯节快乐。', '友好'),
            ('Wishing you and your colleagues a Merry Christmas and a happy New Year.', '祝您与同事圣诞与新年快乐。', '友好'),
            ('Our factory will be closed for the Lunar New Year from 12 to 25 February.', '我厂春节 2 月 12 日至 25 日放假。', '中性'),
            ('We will resume production on 26 February and confirm your order status by 28 February.', '我们将于 2 月 26 日复工，2 月 28 日前确认您的订单状态。', '中性'),
            ('For anything urgent during the holiday, you can reach me on WhatsApp.', '假期期间有急事可通过 WhatsApp 联系我。', '中性'),
        ]),
        ('negotiation', '谈判与承诺 · Negotiation', [
            ('Compared with what — another quote or your target budget?', '和什么相比——别家报价还是您的目标预算？', '中性'),
            ('Prices are firm for 30 days; after that they follow the chip price.', '价格 30 天内固定，之后按芯片价格调整。', '中性'),
            ('Let me read that back to make sure I have it right.', '我复述一遍，确认没理解错。', '中性'),
            ('We can agree to a trial order of 300 pcs at the same unit price.', '我们可以按同一单价接受 300 件试单。', '中性'),
            ('I want to make sure this is something we can commit to in writing.', '我想确认这一点我们可以书面承诺。', '委婉'),
            ('Could we put this in writing so both teams are aligned?', '我们可以书面确认，让双方团队口径一致吗？', '委婉'),
            ('We are very interested — would a sample by Friday help you evaluate?', '我们很有兴趣——周五前寄样方便您评估吗？', '友好'),
            ('Where are you in your decision process?', '您那边的决策进行到哪一步了？', '中性'),
            ('Is the approval done on your side, or is anyone else involved?', '贵司这边已经批准了吗，还是还需要其他人参与？', '中性'),
            ('We will send a written confirmation of everything agreed today.', '我们会把今天商定的内容书面确认。', '中性'),
        ]),
        ('conflict', '面子与冲突 · Face & Conflict', [
            ('Thank you for raising this — let me look into it and come back to you.', '谢谢您提出来——我查一下再回复您。', '委婉'),
            ('That was my mistake — it delayed your clearance by two days.', '是我的失误——耽误了您两天清关。', '中性'),
            ('I have sent the figures in case it helps.', '我把数字发过去，供您参考。', '委婉'),
            ('Could we discuss this separately from the group?', '我们可以单独沟通此事吗？', '委婉'),
            ('Thank you for catching that. I\'ll correct it in the summary.', '谢谢您指出，我会在纪要里更正。', '友好'),
            ('I had a slightly different number — could you check yours?', '我这里的数字略有出入——您能否核对一下？', '委婉'),
            ('If it\'s not a priority now, I\'ll follow up on 15 May.', '如果现在不急，我 5 月 15 日再跟进。', '中性'),
            ('I understand — let me share what we can do differently next time.', '理解——我说说下次我们能怎么改进。', '委婉'),
            ('We need your call on X. Two options: A or B. I recommend B.', 'X 需要您决定。两个方案 A 或 B，我建议 B。', '中性'),
            ('We can meet the date only if we shift the spec to 4000K — should we check with the client?', '只有把规格改为 4000K 才能按期——是否和客户确认？', '中性'),
            ('Noted — I\'ll confirm the date by Thursday.', '收到——我周四前确认日期。', '中性'),
            ('Got it, thanks. I\'ll take care of it today.', '明白了，谢谢。我今天处理。', '友好'),
        ]),
    ]
    n = sum(len(g[2]) for g in groups)
    assert n == 50, n
    T.phrases_page(CFG, 'phrases',
        title='跨文化分寸句式库 · 外贸英语学习站',
        desc='50 条跨文化分寸短句：同一句话的直接/中性/委婉三档、区域分寸、节日与排期、谈判与承诺、面子与冲突五组，中英对照并标语气档位。',
        eyebrow='跨文化分寸句式库 · 50 条',
        h1='50 条分寸短句，标好直接 / 中性 / 委婉',
        lead='按用的地方分：分寸三档 → 区域分寸 → 节日排期 → 谈判承诺 → 面子冲突。',
        placeholder='搜索英文或中文，例如：difficult、斋月、shift、face…',
        groups=groups, prefix='q',
        prev=('/culture/calendar', '节日日历'), next_=('/culture/checklist', '8 项检查清单'))


# =====================================================================  清单
def build_checklist():
    toc = [('check', '8 项清单'), ('tone', '三档速查'), ('rules', '四条别贴标签')]
    groups = [
        ('发信与邀约前 · 3 项', [
            ('q1', '先看对方日历：工作周、周末、斋月、农历新年、圣诞假期', '海湾周五周六休息；斋月工时缩短；春节前 4–6 周截单'),
            ('q2', '称呼与档位对：德国 Herr/Frau，英国 Ms/Mr，美国 second-name；语气在三档里选一档', '拿不准用中性偏委婉；请求必须带日期或二选一'),
            ('q3', '按对方当地时间早上发；避免对方周五下午发重要事项', '重要事项选周二到周四上午；节前一周只确认、不加新需求'),
        ]),
        ('谈判或会面前 · 3 项', [
            ('q4', '找到拍板的人：谁发起、谁影响、谁签字', '美国授权明确；德国分流程把关；日本集体共识；海湾老板/中间人'),
            ('q5', '让步换成条件：量、付款、交期或规格', '不无条件降价；每一轮让步都要换一样东西'),
            ('q6', '准备「不」的四种说法：缓语、条件、替代、时间', 'That may be difficult / We could if … / We can do X instead / Let me come back by Friday'),
        ]),
        ('冲突或出问题时 · 2 项', [
            ('q7', '先处理事实与流程，不公开评价人；能给替代或方案', '私下纠错 + 给替代；对外统一口径'),
            ('q8', '对方拒绝或沉默时：问下一步与时间，不情绪化解读', 'May I ask what the next step would be, and when is a good time to follow up?'),
        ]),
    ]
    after = [h2('tone', '02', '三档速查：五句话的三种说法') + table(['场景', '直接', '中性', '委婉'], [
        ['拒绝高价', '<span class="en">Your price is too high.</span>', '<span class="en">Our target is below this level.</span>', '<span class="en">Your price is a little above the budget for this project.</span>'],
        ['催回复', '<span class="en">Please reply today.</span>', '<span class="en">Could you confirm by 17:00 today?</span>', '<span class="en">When you have a moment, could you confirm by 17:00 today?</span>'],
        ['说不', '<span class="en">No, we can\'t.</span>', '<span class="en">We can\'t offer that at this volume.</span>', '<span class="en">That may be difficult for us — could we look at an alternative?</span>'],
        ['指出错误', '<span class="en">You are wrong.</span>', '<span class="en">I think there may be a difference — I have 998 pcs.</span>', '<span class="en">Just to make sure we have the same numbers — could you check yours?</span>'],
        ['要求提前', '<span class="en">We need it sooner.</span>', '<span class="en">Could you pull the delivery forward to 20 May?</span>', '<span class="en">Would it be possible to look at an earlier date, say 20 May?</span>'],
    ]),
        h2('rules', '03', '四条别贴标签') + steps([
            ('看行为，不看国籍', '同一个国家里的行业、公司、代际差异可能比跨国更大；区域卡片只决定第一句话。'),
            ('先中性，再调整', '第一次往来用中性档；对方的回信就是最可靠的反馈。'),
            ('请求要可执行', '「方便时看一下」不是委婉；带上日期、数量或二选一。'),
            ('留一个台阶', '任何拒绝都要带替代方案或下次时间；没有下一步的拒绝，等于关死门。'),
        ])]
    T.checklist_page(CFG, 'checklist',
        title='跨文化沟通检查清单 · 外贸英语学习站',
        desc='跨文化沟通 8 项检查清单：发信与邀约前 3 项、谈判与会面前 3 项、冲突与出问题 2 项；附三档速查表与四条别贴标签。勾选状态独立记在本机浏览器。',
        eyebrow='发信前 · 谈之前 · 冲突时',
        h1='跨文化沟通检查清单',
        toc=toc, key='culture-check', done_msg='可以按下发送了',
        lead='跨文化失礼，多半不是不知道习俗，而是<strong>忘了看对方此刻在哪</strong>：周五是不是他的休息日、现在是斋月还是圣诞、这句话在三档里该选哪一档。<br />这张清单分发信前、谈之前、冲突时三段共 8 项，勾选状态只存在本机浏览器，与邮件、展会、电话会议、开发跟进、合同条款五份清单分开记。',
        intro_title='发信前 / 谈之前 / 冲突时 8 项', groups=groups, after=after,
        prev=('/culture/phrases', '50 条句式库'), next_=('/culture/quiz', '10 题自测'))


# =====================================================================  自测
def build_quiz():
    qs = [
        ('直接度', '客户回了一封很长的邮件，最后写 <span class="en">We will consider this internally.</span> 最合适的下一步是？',
         [('等对方消息，十天后再看。', False),
          ('再发一封：<span class="en">May I ask what the next step would be on your side, and when would be a good time to follow up?</span>', True),
          ('回复：<span class="en">Why? What is the problem?</span>', False),
          ('直接给折扣，促成决定。', False)],
         '「考虑」可能是流程，也可能是婉拒。用「下一步是谁、何时」的确认式提问，既给对方台阶，也让你知道该不该等。'),
        ('英国 · understatement', '英国客户看了你的新方案说：<span class="en">That\'s an interesting approach.</span> 你该怎么理解？',
         [('这是称赞，可以马上推进。', False),
          ('可能是保留意见；可以问 <span class="en">Would you prefer a different approach?</span>', True),
          ('是很生气，需要道歉。', False),
          ('是完全同意。', False)],
         '英式表达常把不同意说轻。<span class="en">Interesting</span> 很多时是「我有保留」。用不逼问的替代方案确认。'),
        ('德国 · 不确定性规避', '德国客户问能不能提前两周交货。你还不知道，最合适的回复是？',
         [('别担心，我们一定尽力。', False),
          ('我确认后于今天 17:00 CET 前答复能否提前到 5 月 20 日。', True),
          ('应该没问题吧。', False),
          ('我问问，尽快回你。', False)],
         '高不确定性规避的对方要的是<strong>具体时间点与明确答案</strong>，即使答案是「暂时不能」。模糊尽力 = 不专业。'),
        ('美国 · 直接度', '美国客户写：<span class="en">Can you do 30 days for 2,000 pcs?</span> 最合适的回复？',
         [('先写三句寒暄，再介绍公司历史。', False),
          ('先给结论：<span class="en">No, 30 days would not work — 35 days is our earliest. Yes on 2,000 pcs at the current price.</span> 再补理由。', True),
          ('只回：<span class="en">We will see.</span>', False),
          ('抄送对方老板投诉。', False)],
         '任务先行的美国客户要「先结论后理由」。先说 yes/no 与关键数字，再解释原因。'),
        ('节日 · 斋月', '海湾客户斋月期间下午没回邮件。你该？',
         [('今晚再发两封并抄送对方老板。', False),
          ('语气放软，约对方当地时间上午的通话：<span class="en">Could we speak at 10:00 your time?</span>', True),
          ('在邮件里问 <span class="en">Why do you not reply?</span>', False),
          ('直接判定对方不想合作，停止跟进。', False)],
         '斋月工时缩短、作息改变，不是「不回你」。尊重对方的作息与宗教时间，约上午、放慢节奏、不在白天约商务午餐。'),
        ('节日 · 农历新年', '你答应客户 2 月 10 日发货，但 2026 年春节是 2 月 17 日。你应该？',
         [('照常发货，不用提前说。', False),
          ('提前 4–6 周通知截单与工厂放假时间，给出节前最后一船与节后复工日期。', True),
          ('等到 2 月 14 日再说要推迟。', False),
          ('让客户自己关注中国假期。', False)],
         '农历新年前后 2–4 周工厂停工、节前两周排产已满。节假日排期要<strong>提前</strong>说清：放假起止、截单日、复工日与紧急联系人。'),
        ('日本 · 决策链', '日本客户说 <span class="en">We need to discuss internally.</span> 一周后还没消息。你会怎么跟进？',
         [('每天一封：<span class="en">Any update?</span>', False),
          ('问流程与对接人：<span class="en">May I ask what the next step is in your process, and who should I send the data to?</span> 并声明 <span class="en">I will follow up on 15 May.</span>', True),
          ('在电话里催：<span class="en">We need your answer now.</span>', False),
          ('降价以加速决定。', False)],
         '日方常需根回し式内部协调。催结论会被视为失礼；问流程、给材料、约定跟进日期，才是推进。'),
        ('印度 · 价格文化', '印度客户第五轮还在压价，说 <span class="en">Your price is still too high.</span> 最好怎么回？',
         [('直接再降 8%。', False),
          ('给条件型让步：<span class="en">I can get closer if we move the volume to 3,000 pcs and the deposit to 50%.</span>', True),
          ('回：<span class="en">Take it or leave it.</span>', False),
          ('不再回复。', False)],
         '印度客户多轮砍价是常态。不无条件降价，把让步与<strong>量、付款、交期</strong>绑定，既显示灵活又守住底线。'),
        ('承诺方式', '中东客户在电话里说 <span class="en">Yes, the payment will be sent next week, insha\'Allah.</span> 你该怎么记录？',
         [('当成下周一定到账，直接排产。', False),
          ('客气地确认日期与凭证：<span class="en">Could we agree on a date for the transfer? Should I resend the bank details today?</span>', True),
          ('质疑对方：<span class="en">Don\'t say insha\'Allah, give me a date.</span>', False),
          ('不回应，等消息。', False)],
         '对宗教用语要尊重，但商务上仍需把<strong>意愿变成日期与凭证</strong>。语气放低、请求具体，是跨文化里最稳的动作。'),
        ('面子 · 冲突', '视频会议里面向英国客户，同事把 MOQ 说错了，你会？',
         [('当场打断：<span class="en">No, that\'s wrong — it\'s 500.</span>', False),
          ('用补充的方式：<span class="en">Just to add — our standard MOQ is 500 pcs, though trial orders can be discussed.</span> 会后私下对齐。', True),
          ('会后当着客户面私下训同事。', False),
          ('假装没听见，之后也不纠正。', False)],
         '公开否掉同事会让客户怀疑团队掌控力；用「补充」而不是「纠正」，既纠正了数字，也保住了所有人的面子。'),
    ]
    T.quiz_page(CFG, 'quiz',
        title='跨文化沟通情景自测 · 外贸英语学习站',
        desc='10 道跨文化商务沟通情景单选题：直接度、英国 understatement、德国交期确认、美国结论先行、斋月、农历新年、日本决策链、印度压价、口头承诺与面子，选完立刻判定并给解析。',
        eyebrow='跨文化情景自测 · 10 题',
        h1='十个跨文化瞬间，看看你会怎么接',
        lead='每题一个真实场景——对方说「考虑一下」、斋月下午没回、第五轮砍价、会上说错数字。选完立刻判定并给解析。错了不丢人；下次遇到就是你的分寸。',
        questions=qs,
        msgs=('全对。三个维度、节日排期、谈判与面子，已经可以带去下一次跨文化会议了。', '基本过关，把错题的说明再看一遍，尤其是节日排期与承诺方式两题。', '建议回到「三个维度」和「节日、宗教与工作周」再过一轮，再回来做一次。'),
        prev=('/culture/checklist', '8 项检查清单'), next_=('/culture/', '← 主题首页'))


if __name__ == '__main__':
    build_home()
    build_dimensions()
    build_west()
    build_asiamena()
    build_holidays()
    build_negotiation()
    build_conflict()
    build_calendar()
    build_phrases()
    build_checklist()
    build_quiz()
    print('culture built: 10 pages')
