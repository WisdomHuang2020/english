# -*- coding: utf-8 -*-
"""自测扩题（B 组）：给 /practice 追加 13 道跨主题综合卷题目（12 → 25 题）。
幂等：practice.html 里已有 data-q="13" 时不再追加题目。
运行：python tools/build_practice_b.py
"""
import io
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
FP = os.path.join(ROOT, 'practice.html')

QUESTIONS = [
    ('展会 · 约看厂', 'Booth 上聊完，客户说有兴趣。想约第二天看厂，最自然的一句？',
     'Which sentence is the most natural?',
     [('Would you be free to visit our factory tomorrow morning? We can pick you up at your hotel at 9.', True),
      ('You must come to see our factory tomorrow.', False),
      ('Please come our factory tomorrow morning, we wait you.', False),
      ('Factory visit is available tomorrow, please confirm.', False)],
     '约请看厂给的是<b>选择题</b>：时间 + 接送安排，客户只需回答「可以 / 改下午」。命令式太硬，「我们等你」是中式直译，公告式没有推进力。'),
    ('展会 · 展后跟进', '展会上交换了名片，回酒店后写第一封跟进邮件。开头最合适的是哪一句？',
     'Which opening line works best?',
     [('It was great meeting you at Booth 3B12 today — thanks for stopping by.', True),
      ('Dear Sir or Madam, we are a leading manufacturer with 20 years’ experience.', False),
      ('Please find our catalogue attached and contact us if interested.', False),
      ('Sorry for the late reply, I have been very busy after the fair.', False)],
     '跟进信第一句要帮对方<b>想起你是谁</b>：展位号 + 当天的场景。A 做到了；其余三句群发感重，B 像公司简介，C 把下一步推给客户，D 先道歉反而没信息。'),
    ('电话 · 听不清', '电话里没听清对方邮箱的域名拼写，最专业的说法是哪一句？',
     'What do you say?',
     [('Sorry, I didn’t catch that. Could you spell the domain again, please?', True),
      ('Please repeat again the email.', False),
      ('Say it again, please.', False),
      ('Your email is difficult to hear.', False)],
     '听不清的标准说法是 <b>I didn’t catch that</b>，再补 Could you…please 就既明确又礼貌。repeat again 语义重复；Say it again 太生硬；「你的邮箱很难听清」是把问题推给对方。'),
    ('视频会议 · 控场', '会议到点了，还有两位同事没上线。你对已经到场的与会者说哪一句最稳？',
     'Which line keeps the meeting under control?',
     [('Let’s give the others two more minutes — while we wait, let me share the updated ETA.', True),
      ('Wait, somebody is still missing.', False),
      ('We must wait for all the people, please be quiet.', False),
      ('I don’t know where they are, let’s keep talking.', False)],
     '控场 = <b>给等待一个时限</b> + 把等待时间利用起来（先过一页能讲的内容）。这样准时的人不会觉得被浪费，迟到的人上线后也跟得上。'),
    ('开发跟进 · 第二封', '第一封开发信发出 5 天没有回复，第二封最该换的角度是？',
     'Which follow-up is most likely to get a reply?',
     [('Adding one useful piece of information: a 20-day lead time from sample approval.', True),
      ('Just following up to see if you got my last email.', False),
      ('Why did you not reply to my email?', False),
      ('I know you are very busy, sorry to bother you again.', False)],
     '跟进信只能做一件事：<b>带来新信息</b>（交期、案例、价格条件、产能）。just following up 没有新东西，等于把压力丢回给客户；质问会减分；先道歉会把自己放低。'),
    ('开发 · 客户说 Not now', '客户回：「Not now — we have stock until Q3.」最该回的下一句是？',
     'Which reply keeps the door open?',
     [('Thanks for letting me know. I’ll check back in early July — is there a better month?', True),
      ('OK, when you have demand please contact me.', False),
      ('Our price will go up next month, so you should order now.', False),
      ('Sorry to hear that, I hope we can cooperate next time.', False)],
     '「现在不要」不等于「永远不要」。正确动作是<b>约定下次联系的时间点</b>，并让对方确认月份；推销涨价会显得急，空泛的「有需要再联系」等于放弃跟进。'),
    ('合同 · Incoterms 写法', '报价单上只写 “FOB Shanghai” 不够。按 Incoterms 2020，完整规范的写法是？',
     'Which is the complete way to write it?',
     [('FOB Shanghai, Incoterms 2020', True),
      ('FOB Shanghai, Incoterms 2000', False),
      ('FOB Shanghai port, China', False),
      ('FOB, Shanghai, 2020', False)],
     'Incoterms 2020 要求写清<b>术语 + 地点 + 版本</b>。版本写错（2000）会带来规则差异；只写港口不写规则版本，出争议时各说各话。'),
    ('合同 · 付款条件', '首次合作的客户要求「100% 发货后 T/T」。你要控风险，最合理的反建议是？',
     'Which counter-proposal is most reasonable?',
     [('For the first order, let’s do 30% T/T deposit and 70% against B/L copy; from the second order we can review the terms.', True),
      ('No, we only accept 100% T/T in advance, sorry.', False),
      ('We can accept, but you must promise to pay on time.', False),
      ('OK, but the price will be 10% higher.', False)],
     '首次合作要同时控风险、留成交：<b>定金 + 见提单副本付款</b>是常见折中，并给「第二单可以再谈」的台阶。硬拒丢单，空口承诺等于没风控，加价惩罚会伤关系。'),
    ('跨文化 · 德国客户', '给德国客户写邮件，请对方确认一个技术参数。最合适的写法是？',
     'Which email is most likely to get a quick confirmation?',
     [('Could you please confirm the insulation temperature rating (max. 90°C) by Friday? We need it to finalize the drawing.', True),
      ('Maybe you can check the temperature thing when you have time.', False),
      ('Please confirm the temperature rating, it is very important!', False),
      ('I would be grateful if you could kindly confirm the temperature rating as soon as possible.', False)],
     '德国商务往来重<b>具体</b>：确认哪一项（带范围）+ 为什么 + 何时前。最后一项客气但没给事项范围也没有日期，对方反而不确定你要什么。'),
    ('跨文化 · 斋月', '斋月期间联系中东客户，以下哪种做法更得体？',
     'Which approach is more appropriate during Ramadan?',
     [('Avoid calls during iftar (the first 30 minutes after sunset), and add a one-line greeting in the email.', True),
      ('Do not contact the customer at all until Ramadan is over.', False),
      ('Call during lunch time — the customer does not eat during the day and has more time.', False),
      ('Do not mention Ramadan in any email, to avoid religious topics.', False)],
     '斋月里业务照常，但作息变了：<b>避开日落后的开斋时段</b>致电或约会议，邮件开头一句 Ramadan Kareem 是加分项。完全不联系会丢掉节奏；午餐时间打电话是想当然。'),
    ('单证 · 信用证品名', '信用证要求品名写 “LED PANEL LIGHT 40W”。商业发票上的品名应该怎么写？',
     'Which product description goes on the commercial invoice?',
     [('LED PANEL LIGHT 40W', True),
      ('LED Panel Light 40W', False),
      ('LED Panel Light 40W, Model PL-4040', False),
      ('LED 面板灯 40W', False)],
     '信用证项下讲<b>单证一致、单单一致</b>：品名照证抄，不多不少。大小写不同可能被挑不符点，擅自加型号（C）也不稳妥；中文品名（D）对外单据不可用。'),
    ('单证 · 甩柜', '船公司通知甩柜（roll-over）。你最该马上向货代确认的三件事是？',
     'What do you need to confirm with the forwarder first?',
     [('The new vessel and ETD, how the bill of lading will be reissued, and any extra charges.', True),
      ('Who is to blame, whether we can claim, and which carrier to use next time.', False),
      ('Whether the customer will be angry, whether to tell them, and when the goods will arrive.', False),
      ('The freight rate of the next sailing, the new booking, and the B/L date only.', False)],
     '甩柜后先要<b>新时间 + 新单证安排</b>（船名航次 / ETD、提单是否重签或改单、是否产生费用），再谈责任。追责以后再谈，信息断档才是客户最在意的。'),
    ('综合 · 到货投诉', '客户来信只有一句：“We have not received the goods and it is already two weeks late.” 第一封回复最该先写哪一句？',
     'Which opening line do you use in your first reply?',
     [('I’m checking with the carrier now and will confirm the latest ETA, with a firm date, by 10:00 tomorrow.', True),
      ('We are very sorry for the delay. Please understand our difficulty.', False),
      ('It is not our fault — the vessel was delayed by the port.', False),
      ('Maybe the goods will arrive next week.', False)],
     '催货 / 投诉类邮件的第一句给<b>事实与新的时间点</b>：谁在核实、什么时候给确定日期。道歉可以放在第二段；推责与「也许下周」只会让客户升级投诉。'),
]


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def q_html(num, label, hint, stem, opts, exp, first_in_section=False):
    if first_in_section:
        head = '        <h2 style="font-size:16px;margin:34px 0 12px;color:var(--color-text-muted);letter-spacing:.08em">D · 综合卷（B 组 · 跨主题 13 题）</h2>\n\n'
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

    if 'data-q="13"' not in s:
        block = ''.join(q_html(13 + i, lab, h, st, o, e, first_in_section=(i == 0)) for i, (lab, h, st, o, e) in enumerate(QUESTIONS))
        # 插在第 12 题之后、#quiz 容器 </div> 之前
        anchor = '\n      </div>\n    </div>\n\n    <div class="callout callout--tip" style="margin-top:26px">'
        assert anchor in s, 'practice.html 结构变了，找不到题目插入点'
        s = s.replace(anchor, '\n' + block.rstrip('\n') + '\n' + anchor, 1)
        changed.append('题目 13–25')

    reps = [
        ('<title>自测 · 邮件英语 · 外贸英语学习站</title>',
         '<title>自测 · 25 题综合卷（邮件 + 跨六主题）| 外贸英语学习站</title>'),
        ('<meta name="description" content="12 道外贸邮件英语自测题：选词填空、语气是否得体、中式表达辨认。答完即给解释与得分。" />',
         '<meta name="description" content="25 道外贸英语自测题：A–C 为邮件英语 12 题（选词填空、场景语气、中式表达辨认），D 为跨主题综合卷 13 题（展会、电话会议、开发跟进、合同条款、跨文化、单证物流）。答完即给解释与得分。" />'),
        ('<p class="eyebrow">自测 · 12 题</p>', '<p class="eyebrow">自测 · 25 题</p>'),
        ('<b id="score">0 / 12</b>', '<b id="score">0 / 25</b>'),
        ('<span id="score-meta">已答 0 / 12 题</span>', '<span id="score-meta">已答 0 / 25 题</span>'),
        ('<div id="quiz" style="grid-column:1 / -1">',
         '<div id="quiz" style="grid-column:1 / -1" data-msg-good="25 / 25 全对：七个主题的关键分寸都拿住了。" data-msg-ok="基本过关，把错题的解释对着对应主题再看一遍。" data-msg-low="建议先按主题地图过一轮，再回来做这套卷子。">'),
        ('''        三组题：选词填空、语气是否得体、中式表达辨认。每题选完立刻判定并给解释——
        错的题比对的题有用，因为那就是你在真实邮件里会踩的坑。''',
         '''        25 道题分两部分：A–C 为邮件英语 12 题（选词填空、场景语气、中式表达辨认），
        D 为跨主题综合卷 13 题（展会、电话会议、开发跟进、合同条款、跨文化、单证物流）。
        每题选完立刻判定并给解释——错的题比对的题有用，因为那就是真实业务里会踩的坑。'''),
        ('''      <span class="co-title">答完之后</span>
      错的题回到对应章节：选词填空看<a href="/email/structure">结构与语气</a>，
      语气题看<a href="/email/structure#tone">语气三档</a>与<a href="/email/operations#payment">催款三段式</a>，
      中式表达看<a href="/email/checklist#chinglish">中式英语 20 组</a>。''',
         '''      <span class="co-title">答完之后</span>
      邮件题（01–12）错题回对应章节：选词填空看<a href="/email/structure">结构与语气</a>，
      语气题看<a href="/email/structure#tone">语气三档</a>与<a href="/email/operations#payment">催款三段式</a>，
      中式表达看<a href="/email/checklist#chinglish">中式英语 20 组</a>。
      综合卷（13–25）错题按题号找主题：展会看<a href="/expo/">展会与客户拜访</a>，
      电话看<a href="/calls/">电话与视频会议</a>，开发看<a href="/outreach/">客户开发与跟进</a>，
      合同看<a href="/contracts/">合同与条款</a>，文化看<a href="/culture/">跨文化沟通</a>，单证看<a href="/docs/">单证与物流</a>。'''),
        ('''          外贸英语学习站。第一个主题做邮件：把询盘、报价、订单、货款、出货、索赔这条主线上真正会用到的结构、句式和语气分寸拆开讲，配可填变量的模板与发送前检查清单。''',
         '''          外贸英语学习站。七个主题（邮件、展会与客户拜访、电话与视频会议、客户开发与跟进、合同与条款、跨文化沟通、单证与物流）把外贸业务从开发到收款的每个场景拆成能直接用的句型、模板和清单；本页是 25 题自测卷：邮件 12 题 + 跨主题综合卷 13 题。'''),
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
