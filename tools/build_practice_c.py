# -*- coding: utf-8 -*-
"""自测扩题（C 组）：给 /practice 追加 15 道进阶题（25 → 40 题）。
覆盖商务习语、行业术语与高频场景各 5 题。
幂等：practice.html 里已有 data-q="26" 时不再追加题目。
运行：python tools/build_practice_c.py
"""
import io
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
FP = os.path.join(ROOT, 'practice.html')

QUESTIONS = [
    # ── 习语 5 题 ────────────────────────────────────────────────
    ("习语 · 谈判让步",
     "客户嫌价格高，你想说「各让一步：10,000 台给 3% 折扣」。哪一句最自然？",
     "Which sentence is the most natural?",
     [("Let’s meet each other halfway on price: 3% off for 10,000 units.", True),
      ("Let’s give-and-take 3% off on price.", False),
      ("Let’s ballpark 3% off on price.", False),
      ("Let’s cut to the chase 3% off on price.", False)],
     "meet (someone) halfway 是「各让一步」；give-and-take 一般作名词或形容词，不当动词用；ballpark 指大概数字，cut to the chase 是直奔主题，都不接具体折扣。"),
    ("习语 · 进度",
     "客户问新品进度，你想说「两款新品正在筹备中，三季度推出」。哪一句最准确？",
     "Which sentence is the most accurate?",
     [("We have two new models in the pipeline for Q3.", True),
      ("Two new models are on the back burner for Q3.", False),
      ("Two new models are up in the air for Q3.", False),
      ("Two new models are down to the wire for Q3.", False)],
     "in the pipeline 是在筹备 / 推进中；on the back burner 是暂时搁置，up in the air 是悬而未决，down to the wire 是拖到最后一刻——后三个都与「按计划推进」相反。"),
    ("习语 · 风险",
     "首票出货前发现标签有小问题，你想建议「趁早解决，别拖大」。哪一句最地道？",
     "Which sentence works best?",
     [("Let’s nip the labelling issue in the bud before the first shipment.", True),
      ("Let’s drop the ball on the labelling issue before the first shipment.", False),
      ("Let’s smooth over the labelling issue in the bud.", False),
      ("Let’s take a hit on the labelling issue before the first shipment.", False)],
     "nip sth in the bud 是「扼杀在萌芽」。drop the ball 是掉链子（弄砸），take a hit 是吃点亏，smooth over 是缓和矛盾且不与 in the bud 搭配。"),
    ("习语 · 会议",
     "会上讨论到价格细节，你想把它移到会后私下谈。最自然的一句是？",
     "Which sentence is the most natural?",
     [("Let’s take the pricing details offline and keep this call on the schedule.", True),
      ("Let’s break the ice on the pricing details later.", False),
      ("Let’s put the pricing details on the same page.", False),
      ("Let’s read between the lines of the pricing details.", False)],
     "take sth offline 是把话题移出当前会议、私下再谈；break the ice 是破冰，on the same page 是「口径一致」（be / get on the same page），read between the lines 是听弦外之音。"),
    ("习语 · 成本",
     "你向老板汇报：8,000 台刚好保本，再往上才有利润。哪一句最准确？",
     "Which sentence is the most accurate?",
     [("At 8,000 units we break even; above that we start making a margin.", True),
      ("At 8,000 units we are in the red; above that we break even.", False),
      ("At 8,000 units we pay through the nose; above that we break even.", False),
      ("At 8,000 units we foot the bill; above that we are in the black.", False)],
     "break even 是收支相抵、保本；in the red 是亏损，in the black 才是盈利；foot the bill 是买单，pay through the nose 是花冤枉钱，都不表示保本点。"),

    # ── 术语 5 题 ────────────────────────────────────────────────
    ("术语 · Incoterms",
     "客户要空运 200 kg 样品。按 Incoterms 2020，以下哪个术语最合适？",
     "Which Incoterms 2020 term fits best?",
     [("FCA (Free Carrier)", True),
      ("FOB (Free On Board)", False),
      ("FAS (Free Alongside Ship)", False),
      ("CIF (Cost, Insurance and Freight)", False)],
     "FCA 适用于任何运输方式（含空运）：卖方把货交给买方指定承运人即完成。FOB、FAS、CIF 都只用于海运或内河运输，空运样品不适用。"),
    ("术语 · 付款方式",
     "首次合作，客户提出「100% 发货后 T/T」。你想用银行信用控风险，最合适的说法是？",
     "Which proposal best protects the seller?",
     [("For the first order, we’d prefer an irrevocable L/C at sight.", True),
      ("For the first order, we’d prefer D/A 90 days.", False),
      ("For the first order, we’d prefer O/A 60 days.", False),
      ("For the first order, we’d prefer an L/C with a soft clause.", False)],
     "不可撤销即期信用证（irrevocable L/C at sight）由银行承担有条件付款责任，适合首次合作；D/A、O/A 是赊销类，风险更高；soft clause 是买方单方控制付款条件的软条款，卖方要规避。"),
    ("术语 · 提单抬头",
     "信用证项下，客户还没付清全款。提单 Consignee 栏最稳妥的写法是？",
     "Which consignee entry is the safest?",
     [("To order of the issuing bank", True),
      ("The buyer’s company name", False),
      ("To order of the applicant", False),
      ("To bearer", False)],
     "信用证项下提单抬头常做成 to order of issuing bank，由开证行控制物权；直接写买方公司名或 to order of applicant 基本等于把货放给买方；to bearer（不记名提单）风险最大，不应使用。"),
    ("术语 · 物流费用",
     "集装箱在码头堆场超过免费期，产生了一笔费用。这属于哪一种？",
     "What is this charge called?",
     [("Demurrage", True),
      ("Detention", False),
      ("Rollover", False),
      ("Transshipment", False)],
     "Demurrage 是集装箱在码头 / 堆场超过免费期产生的费用；Detention 是提离码头后超期占用箱子的费用；Rollover 是甩柜；Transshipment 是中转。"),
    ("术语 · 合同条款",
     "合同写：“Late delivery shall attract liquidated damages of 0.3% of the order value per week, capped at 5%.” 这里的 liquidated damages 指什么？",
     "What does “liquidated damages” mean here?",
     [("预先约定的迟延违约金：每周 0.3%，上限 5%", True),
      ("买方无故取消订单时的全额赔偿", False),
      ("不可抗力造成的损失金额", False),
      ("产品质量索赔的全部赔偿", False)],
     "liquidated damages (LD) 是合同预先约定的违约金，写明计算方式与上限；capped at 5% 就是上限。shall 表示强制义务。它针对的是约定的违约情形（这里是迟延交货），不是不可抗力或全部质量损失。"),

    # ── 场景 5 题 ────────────────────────────────────────────────
    ("场景 · 展会",
     "展会上一位客户只在你的展位停留一分钟，之前已在别家留过资料。最合适的下一步是？",
     "What is the best next step?",
     [("Give one concrete highlight, ask one specific question about their project, and propose a 10-minute meeting.", True),
      ("Hand over the full price list and contract template and ask for a signature.", False),
      ("Ask for a business card and promise the lowest price on the market.", False),
      ("Say “Welcome, please have a look” and wait for the visitor to ask.", False)],
     "展会只有一分钟时，要给对方「留下来的理由」：一个具体亮点 + 一个需求问题 + 一个短约。上来塞价目表 / 合同、空口承诺最低价、完全被动都会让线索流走。"),
    ("场景 · 视频会议",
     "视频会议中对方说：“Sorry, you’re breaking up — could you repeat the last point?” 你最该怎么回应？",
     "How should you respond?",
     [("Slow down, repeat the key point, and check that the other side can hear you now.", True),
      ("Repeat the same sentence louder and faster.", False),
      ("Tell them to read the email instead.", False),
      ("Say “It’s fine, never mind” and skip the point.", False)],
     "breaking up 指声音 / 画面断续。正确做法是放慢、重复要点并确认对方能听清；加快语速只会更糟，推给邮件或直接跳过会让会议脱节。"),
    ("场景 · 开发信",
     "你在 LinkedIn 找到目标公司的采购总监，但官网没有公开邮箱。开发的第一步最合适的是？",
     "What is the best first step?",
     [("Send a short, specific connection request that says why you are reaching out, without a heavy attachment.", True),
      ("Send three paragraphs of company introduction and a 12-page PDF in the first message.", False),
      ("Buy an email list and send the catalogue to everyone.", False),
      ("Call the front desk and ask for the purchasing director, quoting your lowest price.", False)],
     "社交平台开发先建立相关性：一两句说明为什么找他、能解决什么，再约下一步。长篇公司介绍 + 大附件、买名单群发、电话硬闯报价都容易被当作骚扰。"),
    ("场景 · 跨文化",
     "日本客户在会议上听完你的交期方案后说：“That may be a little difficult.” 最合理的理解是？",
     "What is the most reasonable interpretation?",
     [("They likely disagree; ask what the concern is and offer an alternative.", True),
      ("They basically agree and just need a little time.", False),
      ("They are asking for a discount.", False),
      ("It is just a polite filler and needs no response.", False)],
     "日式商务表达很少直接说 No；a little difficult / we will study it 往往表示委婉拒绝或强烈保留。应主动确认顾虑（交期、成本或规格）并给出可选项，而不是当作同意。"),
    ("场景 · 到货投诉",
     "客户来信：“We found 120 pcs with scratched diffusers in the last shipment. Please advise.” 第一封回复最该包含什么？",
     "What should your first reply include?",
     [("Confirm the quantity and batch, apologize, say you are checking now, and offer evidence steps plus remedies such as replacement or credit.", True),
      ("Explain that scratches in transit are unavoidable and ask the customer to accept them.", False),
      ("Ask the customer to send all 120 pcs back before discussing anything.", False),
      ("Ask how much money they want and avoid putting anything in writing.", False)],
     "质量异议第一封先接住事实：确认数量与批次、致歉、说明马上核查，并给出取证要求（照片 / 箱唛 / 签收备注）与补救选项（补货或折价 / 贷记单）。推卸责任、先退货、私下赔钱了事都不专业。"),
]


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def q_html(num, label, hint, stem, opts, exp, first_in_section=False):
    if first_in_section:
        head = '        <h2 style="font-size:16px;margin:34px 0 12px;color:var(--color-text-muted);letter-spacing:.08em">E · 进阶卷（C 组 · 习语、术语与场景 15 题）</h2>\n\n'
    else:
        head = ''
    lines = [head + '        <div class="quiz-q" data-q="%d">' % num,
             '          <h3>%02d</h3>' % num,
             '          <p class="q-hint">%s</p>' % esc(label + ' · ' + hint),
             '          <p class="q-stem">%s</p>' % esc(stem)]
    for txt, right in opts:
        lines.append('          <button class="opt" type="button" data-correct="%s">%s</button>' % ('true' if right else 'false', esc(txt)))
    lines.append('          <p class="q-exp" hidden>%s</p>' % exp)
    lines.append('        </div>\n')
    return '\n'.join(lines) + '\n'


def main():
    s = io.open(FP, encoding='utf-8').read()
    changed = []

    if 'data-q="26"' not in s:
        block = ''.join(q_html(26 + i, lab, h, st, o, e, first_in_section=(i == 0)) for i, (lab, h, st, o, e) in enumerate(QUESTIONS))
        anchor = '\n      </div>\n    </div>\n\n    <div class="callout callout--tip" style="margin-top:26px">'
        assert anchor in s, 'practice.html 结构变了，找不到题目插入点'
        s = s.replace(anchor, '\n' + block.rstrip('\n') + '\n' + anchor, 1)
        changed.append('题目 26–40')

    reps = [
        ('<title>自测 · 25 题综合卷（邮件 + 跨六主题）| 外贸英语学习站</title>',
         '<title>自测 · 40 题综合卷（邮件 + 跨七主题 + 习语术语）| 外贸英语学习站</title>'),
        ('<meta name="description" content="25 道外贸英语自测题：A–C 为邮件英语 12 题（选词填空、场景语气、中式表达辨认），D 为跨主题综合卷 13 题（展会、电话会议、开发跟进、合同条款、跨文化、单证物流）。答完即给解释与得分。" />',
         '<meta name="description" content="40 道外贸英语自测题：A–C 为邮件英语 12 题（选词填空、场景语气、中式表达辨认），D 为跨主题综合卷 13 题（展会、电话会议、开发跟进、合同条款、跨文化、单证物流），E 为进阶卷 15 题（商务习语、行业术语与高频场景）。答完即给解释与得分。" />'),
        ('<p class="eyebrow">自测 · 25 题</p>', '<p class="eyebrow">自测 · 40 题</p>'),
        ('<b id="score">0 / 25</b>', '<b id="score">0 / 40</b>'),
        ('<span id="score-meta">已答 0 / 25 题</span>', '<span id="score-meta">已答 0 / 40 题</span>'),
        ('data-msg-good="25 / 25 全对：七个主题的关键分寸都拿住了。"',
         'data-msg-good="40 / 40 全对：七个主题、习语与术语的关键分寸都拿住了。"'),
        ('''        25 道题分两部分：A–C 为邮件英语 12 题（选词填空、场景语气、中式表达辨认），
        D 为跨主题综合卷 13 题（展会、电话会议、开发跟进、合同条款、跨文化、单证物流）。
        每题选完立刻判定并给解释——错的题比对的题有用，因为那就是真实业务里会踩的坑。''',
         '''        40 道题分三部分：A–C 为邮件英语 12 题（选词填空、场景语气、中式表达辨认），
        D 为跨主题综合卷 13 题（展会、电话会议、开发跟进、合同条款、跨文化、单证物流），
        E 为进阶卷 15 题（商务习语、行业术语与高频场景各 5 题）。
        每题选完立刻判定并给解释——错的题比对的题有用，因为那就是真实业务里会踩的坑。'''),
        ('''      合同看<a href="/contracts/">合同与条款</a>，文化看<a href="/culture/">跨文化沟通</a>，单证看<a href="/docs/">单证与物流</a>。
    </div>''',
         '''      合同看<a href="/contracts/">合同与条款</a>，文化看<a href="/culture/">跨文化沟通</a>，单证看<a href="/docs/">单证与物流</a>。
      进阶卷（26–40）错题回配套：习语看<a href="/idioms/">商务习语卡片</a>，
      术语看<a href="/glossary/terms">行业词汇 · 主题术语</a>，再到<a href="/glossary/">行业词汇库</a>查缩写与高频词。
    </div>'''),
        ('本页是 25 题自测卷：邮件 12 题 + 跨主题综合卷 13 题。',
         '本页是 40 题自测卷：邮件 12 题 + 跨主题综合卷 13 题 + 习语术语进阶卷 15 题。'),
    ]
    for a, b in reps:
        if a in s:
            s = s.replace(a, b, 1)
            changed.append(a[:24])
        elif b not in s:
            raise AssertionError('找不到待替换文本：' + a[:50])

    io.open(FP, 'w', encoding='utf-8', newline='\n').write(s)
    n = len(re.findall(r'class="quiz-q"', s))
    print('practice.html updated; quiz-q =', n, '; changed:', len(changed))


if __name__ == '__main__':
    main()
