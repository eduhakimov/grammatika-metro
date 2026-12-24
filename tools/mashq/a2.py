# -*- coding: utf-8 -*-
"""A2 daraja mashqlari. Matn, misol va savollar shu sayt uchun noldan yozilgan, darslikdan olinmagan. Format: a1.py ga qarang."""
from a1 import T, Y, G

U = [
("Past Simple va Past Continuous", "Past Simple и Past Continuous", ["past-cont", "past-simple"],
"""• Davom etayotgan ish (was / were + Ving): o'tmishdagi aniq bir paytda ish hali tugamagan edi.
  I was cooking at seven o'clock. — Soat yettida ovqat pishirayotgan edim.
• Uni bo'lgan qisqa voqea (V2): when dan keyin ko'pincha Past Simple keladi.
  The phone rang when I was cooking. — Ovqat pishirayotganimda telefon jiringladi.
• while va when: while uzoq davom etgan ish oldida, when qisqa voqea oldida turadi.
  While we were walking, it started to snow. — Ketayotganimizda qor yog'a boshladi.""",
"""• Действие в процессе (was / were + Ving): в определённый момент прошлого оно ещё не закончилось.
  I was cooking at seven o'clock. — В семь часов я готовил.
• Короткое событие, которое его прервало (V2): после when чаще стоит Past Simple.
  The phone rang when I was cooking. — Когда я готовил, зазвонил телефон.
• while и when: while стоит перед длительным действием, when перед коротким событием.
  While we were walking, it started to snow. — Пока мы шли, пошёл снег.""",
[(T, """While I ___ to work, I saw an old friend. # was walking # walk # am walking
The phone rang while she ___ a shower. # was having # is having # were having
He ___ his leg while he was playing football. # broke # was breaking # breaks
What ___ at nine last night? # were you doing # did you doing # you were doing
We ___ in the forest when the storm began. # were camping # was camping # are camping
As soon as the bell rang, the pupils ___ the room. # left # were leaving # leave
It ___ when I woke up, so I took an umbrella. # was raining # rains # is raining
I ___ my keys while I was running for the bus. # dropped # was dropping # drop"""),
(Y("Qavsdagi fe'lni Past Simple yoki Past Continuous shaklida yozing.", "Поставьте глагол в скобках в Past Simple или Past Continuous."), """They ___ chess when I came in, so I sat down and watched. (play) # were playing
She ___ her finger while she was slicing bread. (cut) # cut
At this time yesterday I ___ over the mountains. (fly) # was flying
While Aziz was washing the car, his son ___ the windows. (clean) # was cleaning|cleaned
Suddenly the dog ___ and everybody stopped. (bark) # barked
The sun ___ when we left home. (shine) # was shining
I ___ a strange noise while I was reading. (hear) # heard
You ___ to me! What did I just say? (not listen) # weren't listening|were not listening"""),
(G(), """sleeping / was / when / the baby / I / arrived # The baby was sleeping when I arrived|When I arrived, the baby was sleeping
doing / were / you / at / what / midnight / ? # What were you doing at midnight
raining / it / was / all / morning # It was raining all morning|All morning it was raining
not / he / was / driving / fast # He was not driving fast
she / while / cooking / was / I / worked # I worked while she was cooking|While she was cooking, I worked|She worked while I was cooking|While I was cooking, she worked
found / I / a coin / while / I / digging / was # I found a coin while I was digging|While I was digging, I found a coin""")]),

("Present Perfect", "Present Perfect", ["pres-perfect"],
"""• Natijasi hozir ko'rinib turgan ish (have / has + V3): qachon bo'lgani aytilmaydi.
  I have lost my key. — Kalitimni yo'qotib qo'ydim.
• Hayotiy tajriba: ever so'roqda, never inkor ma'noda ishlatiladi.
  Have you ever ridden a horse? — Hech ot minganmisiz?
• Yordamchi so'zlar
So'z | Ma'nosi | O'rni
just | hozirgina | V3 oldida
already | allaqachon | V3 oldida
yet | hali, hanuz | gap oxirida
• for va since: for muddat bilan, since boshlangan payt bilan keladi.
  We have lived here for ten years. — Bu yerda o'n yildan beri yashaymiz.
  She has worked here since 2020. — U 2020-yildan beri shu yerda ishlaydi.""",
"""• Действие с результатом сейчас (have / has + V3): когда оно произошло, не говорится.
  I have lost my key. — Я потерял ключ.
• Жизненный опыт: ever ставится в вопросе, never придаёт отрицательный смысл.
  Have you ever ridden a horse? — Вы когда-нибудь ездили верхом?
• Слова-помощники
Слово | Значение | Место
just | только что | перед V3
already | уже | перед V3
yet | ещё, уже | в конце
• for и since: for указывает срок, since указывает начало.
  We have lived here for ten years. — Мы живём здесь десять лет.
  She has worked here since 2020. — Она работает здесь с 2020 года.""",
[(T, """I have never ___ a camel. # ridden # rode # ride
She ___ already finished her homework. # has # have # is
Have you ___ been to Khiva? # ever # never # yet
The bus hasn't arrived ___. # yet # already # just
We have lived here ___ 2015. # since # for # from
They have been married ___ ten years. # for # since # ago
Someone ___ my umbrella. I can't find it. # has taken # have taken # is taken
He has ___ left. You can still catch him. # just # yet # ever"""),
(Y("Qavsdagi fe'lni Present Perfect shaklida yozing.", "Поставьте глагол в скобках в Present Perfect."), """I ___ my passport, so I can't travel. (lose) # have lost
We ___ this film twice. (see) # have seen
My uncle ___ a new tractor. Come and look! (buy) # has bought|'s bought
I ___ him since Monday. (not see) # haven't seen|have not seen
The children ___ all the cake. There is nothing left. (eat) # have eaten
The rain ___ yet. (not stop) # hasn't stopped|has not stopped
You ___ a lot since last year! (grow) # have grown
They ___ each other for years. (know) # have known"""),
(G(), """never / I / tried / have / sushi # I have never tried sushi
you / ever / have / broken / a bone / ? # Have you ever broken a bone
just / she / has / woken / up # She has just woken up|She's just woken up
not / they / have / paid / yet # They have not paid yet|They have not yet paid
for / we / have / worked / here / a year # We have worked here for a year
long / how / have / you / been / ill / ? # How long have you been ill""")]),

("Past Simple yoki Present Perfect", "Past Simple или Present Perfect", ["pp-vs-ps"],
"""• Payti aytilgan ish (V2): yesterday, last week, in 2019, ago bilan faqat Past Simple.
  I saw him yesterday. — Uni kecha ko'rdim.
• Hozir bilan bog'langan ish (have / has + V3): since, so far, never, already bilan Present Perfect.
  I have seen him three times so far. — Uni hozirgacha uch marta ko'rdim.
• When bilan savol: when doim aniq paytni so'raydi, shuning uchun Past Simple keladi.
  When did you arrive? — Qachon yetib keldingiz?""",
"""• Время указано (V2): с yesterday, last week, in 2019, ago только Past Simple.
  I saw him yesterday. — Я видел его вчера.
• Связь с настоящим (have / has + V3): с since, so far, never, already ставится Present Perfect.
  I have seen him three times so far. — Пока что я видел его три раза.
• Вопрос с When: when спрашивает о точном времени, поэтому нужен Past Simple.
  When did you arrive? — Когда вы приехали?""",
[(T, """I ___ my old teacher yesterday. # saw # have seen # see
She ___ in Fergana since she was born. # has lived # lived # lives
___ you watch the match last night? # Did # Have # Do
We ___ this museum three times so far. # have visited # visited # visit
They ___ to Bukhara in 2019. # moved # have moved # move
He ___ ill since Friday. # has been # was # is
The writer died in 1941. He ___ eleven books. # wrote # has written # writes
I ___ to anyone since breakfast. # haven't spoken # didn't speak # don't speak"""),
(Y("Qavsdagi fe'lni Past Simple yoki Present Perfect shaklida yozing.", "Поставьте глагол в скобках в Past Simple или Present Perfect."), """I ___ this book two years ago. (read) # read
She ___ here since 2020. (work) # has worked|'s worked|has been working|'s been working
We ___ Tashkent last spring. (visit) # visited
He ___ to London, so he can't tell you about it. (never be) # has never been|'s never been
It ___ very cold last week. (be) # was
They ___ ten matches so far this season. (win) # have won
My grandfather ___ this house in 1975. (build) # built
I ___ anything since yesterday. (not eat) # haven't eaten|have not eaten"""),
(G(), """did / when / arrive / they / ? # When did they arrive
I / an hour / ago / ate # I ate an hour ago|An hour ago I ate
has / he / since / been / Monday / away # He has been away since Monday|He's been away since Monday
we / never / met / have / before # We have never met before
not / she / did / call / yesterday # She did not call yesterday|Yesterday she did not call
have / already / I / paid / the bill # I have already paid the bill|I have paid the bill already""")]),

("Kelajak: will, going to, Present Continuous", "Будущее: will, going to, Present Continuous", ["will", "going-to", "fut-compare"],
"""• Shu onda qilingan qaror, va'da, taxmin (will + V1): inkorda won't bo'ladi.
  I will help you. — Sizga yordam beraman.
• Oldindan niyat yoki ko'rinib turgan belgi (am / is / are + going to + V1): qaror ilgari qilingan.
  It is going to rain. — Yomg'ir yog'adigan ko'rinadi.
• Kelishilgan reja (am / is / are + Ving): vaqti va joyi tayin bo'lgan ish.
  We are meeting Sardor at five. — Soat beshda Sardor bilan uchrashamiz.""",
"""• Решение в момент речи, обещание, прогноз (will + V1): в отрицании won't.
  I will help you. — Я вам помогу.
• Намерение или видимый признак (am / is / are + going to + V1): решение принято раньше.
  It is going to rain. — Похоже, пойдёт дождь.
• Договорённость (am / is / are + Ving): время и место уже назначены.
  We are meeting Sardor at five. — В пять мы встречаемся с Сардором.""",
[(T, """The phone is ringing. Don't get up, I ___ it. # will answer # answer # answered
Look at those black clouds! It ___. # is going to rain # rains # rained
We ___ the doctor at four. I have the appointment card. # are seeing # is seeing # saw
I think Nodira ___ the exam. # will pass # passing # to pass
___ you help me with this bag, please? # Will # Are # Have
They ___ to build a school here next year. # are going # will # go
I promise I ___ tell anyone. # won't # am not # not
She ___ married in May. The hall is booked. # is getting # got # get"""),
(Y("will, won't, going, is yoki are yozing.", "Впишите will, won't, going, is или are."), """Don't worry, I ___ help you. # will|'ll
What are you ___ to cook tonight? # going
I'm sorry. I ___ be late again, I promise. # won't|will not
He ___ going to sell his car next month. # is|'s
We ___ not going to wait any longer. # are|'re
Perhaps it ___ snow tomorrow. # will
Are your parents ___ to come with us? # going
I'm sure our team ___ win. They are the best. # will"""),
(G(), """going / she / to / is / study / medicine # She is going to study medicine
will / you / where / be / at noon / ? # Where will you be at noon
we / tomorrow / leaving / are # We are leaving tomorrow|Tomorrow we are leaving
not / I / will / forget / you # I will not forget you
they / going / are / to / move / ? # Are they going to move
think / I / will / he / win # I think he will win""")]),

("must, have to, should", "must, have to, should", ["must-have-to", "should"],
"""• Majburiyat: must qoida yoki so'zlovchining talabi, have to sharoit talabi.
  You must stop at a red light. — Qizil chiroqda to'xtash shart.
  She has to get up at five. — U soat beshda turishiga to'g'ri keladi.
• Inkorda ma'no har xil
Shakl | Ma'nosi
mustn't | mumkin emas
don't have to | shart emas
• O'tgan zamon (had to + V1): must ning o'tgan zamoni ham had to.
  We had to walk home. — Uyga piyoda ketishga majbur bo'ldik.
• Maslahat (should / shouldn't + V1): majburlamaydi, tavsiya beradi.
  You should rest. — Dam olganingiz ma'qul.""",
"""• Обязанность: must это правило или требование говорящего, have to требуют обстоятельства.
  You must stop at a red light. — На красный свет нужно остановиться.
  She has to get up at five. — Ей приходится вставать в пять.
• В отрицании смысл разный
Форма | Значение
mustn't | нельзя
don't have to | не обязательно
• Прошедшее время (had to + V1): для must тоже используется had to.
  We had to walk home. — Нам пришлось идти домой пешком.
• Совет (should / shouldn't + V1): не заставляет, а рекомендует.
  You should rest. — Вам стоит отдохнуть.""",
[(T, """It's the law. You ___ wear a seat belt. # must # mustn't # don't have to
You look ill. You ___ see a doctor. # should # shouldn't # mustn't
Tomorrow is a holiday, so I ___ get up early. # don't have to # mustn't # must
You ___ touch that wire. It's dangerous! # mustn't # don't have to # must
She ___ wear a uniform at her school. # has to # have to # must to
___ you have to work last Saturday? # Did # Do # Must
We ___ walk home because there were no buses. # had to # must # have to
You ___ eat so much sugar. It's bad for you. # shouldn't # don't have to # should"""),
(Y("have to ning mos shaklini yozing. (not) bo'lsa, inkor shakl kerak.", "Впишите нужную форму have to. Если стоит (not), нужна отрицательная форма."), """My father ___ start work at six. # has to
I ___ finish this report today. My boss is waiting. # have to
Yesterday we ___ stay at home because of the storm. # had to
Entrance is free. You ___ pay. (not) # don't have to|do not have to
Karima ___ cook today. We are eating out. (not) # doesn't have to|does not have to
Last year he ___ wear a tie at work. His boss didn't mind. (not) # didn't have to|did not have to
All drivers ___ stop at a red light. # have to
If you lose your card, you will ___ call the bank. # have to"""),
(G(), """should / you / more / drink / water # You should drink more water
not / we / must / be / late # We must not be late
have / to / I / do / go / ? # Do I have to go
has / she / to / leave / now # She has to leave now|Now she has to leave
shouldn't / you / late / work / so # You shouldn't work so late
should / what / I / do / ? # What should I do""")]),

("may, might, could: ehtimol", "may, might, could: вероятность", ["may-might"],
"""• Ehtimol (may / might / could + V1): aniq bilmaymiz, bo'lishi ham, bo'lmasligi ham mumkin.
  It might snow tonight. — Bugun kechasi qor yog'ishi mumkin.
• Inkor (may not / might not + V1): balki bo'lmas degan ma'no beradi.
  She might not come. — U kelmasligi mumkin.
• Ruxsat so'rash (May I + V1): xushmuomala so'rov.
  May I open the window? — Derazani ochsam maylimi?
• may be va maybe: may be fe'l bo'lib gap ichida turadi, maybe esa balki degan so'z, gap boshida keladi.
  He may be at home. — U uyda bo'lishi mumkin.""",
"""• Вероятность (may / might / could + V1): точно не знаем, возможно и да, и нет.
  It might snow tonight. — Ночью может пойти снег.
• Отрицание (may not / might not + V1): возможно, этого не будет.
  She might not come. — Она может не прийти.
• Просьба о разрешении (May I + V1): вежливый вопрос.
  May I open the window? — Можно открыть окно?
• may be и maybe: may be это глагол внутри предложения, maybe значит «может быть» и стоит в начале.
  He may be at home. — Возможно, он дома.""",
[(T, """Take a coat. It ___ be cold later. # might # can't # mustn't
I'm not sure, but we ___ go to the mountains on Saturday. # might # must # can't
She isn't answering. She ___ be busy. # may # can't # mustn't
He ___ not come tonight. He hasn't decided yet. # may # can # must
___ I sit here? # May # Will # Would
Ask Rustam. He ___ know the answer. # might # might to # mights
It ___ the postman, but I'm not sure. # could be # can't be # is being
I'm not certain, but they ___ asleep. # may be # maybe # may are"""),
(Y("might yoki might not va qavsdagi fe'lni yozing.", "Впишите might или might not и глагол в скобках."), """We ___ late. The traffic is bad. (be) # might be
I ___ a new laptop, but I haven't decided. (buy) # might buy
She ___ to the party. She has an exam tomorrow. (not come) # might not come
Don't throw it away. We ___ it one day. (need) # might need
The shop ___ open. It's a holiday. (not be) # might not be
Be careful on the ice. You ___. (fall) # might fall
They ___ this summer. Their house is too small. (move) # might move
Speak louder. He ___ you. (not hear) # might not hear"""),
(G(), """might / it / tonight / snow # It might snow tonight|Tonight it might snow
may / I / use / your / pen / ? # May I use your pen
not / we / might / have / time # We might not have time
be / she / may / at / work # She may be at work
could / the answer / be / wrong # The answer could be wrong
might / I / with / you / come # I might come with you""")]),

("Shart gap: First Conditional", "Условие: First Conditional", ["cond-0-1"],
"""• Haqiqiy shart (If + Present Simple, will + V1): if dan keyin will qo'yilmaydi.
  If it rains, we will stay at home. — Yomg'ir yog'sa, uyda qolamiz.
• O'rni almashsa: if o'rtada kelsa, vergul kerak emas.
  We will stay at home if it rains. — Yomg'ir yog'sa, uyda qolamiz.
• unless va when: unless agar bo'lmasa degani, when dan keyin ham will qo'yilmaydi.
  I will call you when I get home. — Uyga yetgach, sizga qo'ng'iroq qilaman.
• Doimiy haqiqat: ikkala qismda ham Present Simple turadi.
  If you heat ice, it melts. — Muzni isitsangiz, eriydi.""",
"""• Реальное условие (If + Present Simple, will + V1): после if не ставится will.
  If it rains, we will stay at home. — Если пойдёт дождь, мы останемся дома.
• Другой порядок: если if стоит в середине, запятая не нужна.
  We will stay at home if it rains. — Мы останемся дома, если пойдёт дождь.
• unless и when: unless значит «если не», после when тоже не ставится will.
  I will call you when I get home. — Я позвоню, когда приду домой.
• Всегда верный факт: в обеих частях стоит Present Simple.
  If you heat ice, it melts. — Если нагреть лёд, он тает.""",
[(T, """If it ___ tomorrow, we will stay at home. # rains # will rain # rained
If you study hard, you ___ the exam. # will pass # passed # passing
She will be angry if you ___ late. # are # will be # were
What will you do if you ___ your job? # lose # will lose # lost
If we don't hurry, we ___ the train. # will miss # missed # missing
I'll call you when I ___ home. # get # will get # got
The plants will die ___ you water them. # unless # if # when
If you ___ ice, it melts. # heat # will heat # heated"""),
(Y("Qavsdagi fe'lning mos shaklini yozing.", "Впишите нужную форму глагола в скобках."), """If she ___ me, I will help her. (ask) # asks
If they come early, we ___ lunch together. (have) # will have|'ll have
You will feel better if you ___ this tea. (drink) # drink
If I ___ my keys, I will sleep at your place. (not find) # don't find|do not find
If the shop is closed tomorrow, I ___ it online. (order) # will order|'ll order
If he ___ carefully, he will have an accident. (not drive) # doesn't drive|does not drive
We ___ you if there is any news. (tell) # will tell|'ll tell
If you mix blue and yellow, you ___ green. (get) # get|will get"""),
(G(), """if / rains / it / we / won't / go # If it rains, we won't go|We won't go if it rains
you / will / if / run / you / fall # If you run, you will fall|You will fall if you run|You will run if you fall|If you fall, you will run
will / what / do / you / if / he / says / no / ? # What will you do if he says no|If he says no, what will you do
if / I / time / have / I / will / come # If I have time, I will come|I will come if I have time
call / me / if / need / you / help # Call me if you need help|If you need help, call me
she / will / wait / if / ask / we # She will wait if we ask|If we ask, she will wait""")]),

("used to: avvallari", "used to: раньше", ["used-to"],
"""• O'tgan odat yoki holat (used to + V1): avval shunday edi, hozir unday emas.
  I used to live in a village. — Avvallari qishloqda yashardim.
• Inkor va so'roq (did + use to + V1): did bor joyda d harfi tushadi.
  She didn't use to like tea. — U avvallari choyni yoqtirmasdi.
  Did you use to play chess? — Avvallari shaxmat o'ynarmidingiz?
• Bir martalik ish: used to emas, oddiy Past Simple ishlatiladi.
  We went to Khiva last year. — O'tgan yili Xivaga bordik.""",
"""• Прошлая привычка или состояние (used to + V1): раньше было, теперь нет.
  I used to live in a village. — Раньше я жил в деревне.
• Отрицание и вопрос (did + use to + V1): рядом с did буква d исчезает.
  She didn't use to like tea. — Раньше она не любила чай.
  Did you use to play chess? — Раньше вы играли в шахматы?
• Разовое действие: вместо used to нужен обычный Past Simple.
  We went to Khiva last year. — В прошлом году мы ездили в Хиву.""",
[(T, """My grandfather ___ ride a horse to school. # used to # use to # was used
___ you use to live in a village? # Did # Do # Were
I didn't ___ like olives, but now I love them. # use to # used to # using to
There ___ to be a cinema here. # used # use # is
She used to ___ long hair. # have # had # having
We ___ to the cinema last Friday. # went # used to go # use to go
He used to smoke, but he ___ any more. # doesn't # didn't # isn't
People ___ have mobile phones in the past. # didn't use to # don't use to # didn't using to"""),
(Y("used to yoki didn't use to va qavsdagi fe'lni yozing.", "Впишите used to или didn't use to и глагол в скобках."), """I ___ football every day when I was ten. (play) # used to play
She ___ coffee, but now she drinks it every morning. (not like) # didn't use to like|did not use to like
This building ___ a factory. Now it's a museum. (be) # used to be
We ___ in Namangan before we came here. (live) # used to live
They ___ a car. They went everywhere on foot. (not have) # didn't use to have|did not use to have
My brother ___ afraid of dogs, but he isn't now. (be) # used to be
People ___ more letters before the internet. (write) # used to write
I ___ vegetables as a child, but I eat them now. (not eat) # didn't use to eat|did not use to eat"""),
(G(), """to / used / we / be / friends # We used to be friends
she / to / used / sing / in / a choir # She used to sing in a choir
you / did / use / to / play / chess / ? # Did you use to play chess
not / he / did / use / to / read # He did not use to read
used / there / to / be / a river / here # There used to be a river here|Here there used to be a river
where / you / did / use / to / work / ? # Where did you use to work""")]),

("Ving yoki to + fe'l", "Ving или to + глагол", ["gerund-inf"],
"""• Ving oladigan fe'llar: enjoy, finish, mind, avoid, keep.
  I enjoy cooking. — Ovqat pishirishni yoqtiraman.
• to + V1 oladigan fe'llar: want, decide, hope, plan, promise, forget, would like.
  We decided to stay. — Qolishga qaror qildik.
• Predlogdan keyin: at, for, in, without kabi so'zlardan keyin doim Ving keladi.
  She left without saying a word. — U bir so'z demay ketdi.
• Maqsad (to + V1): nima uchun degan savolga javob beradi.
  He went out to buy bread. — U non olgani chiqib ketdi.""",
"""• Глаголы с Ving: enjoy, finish, mind, avoid, keep.
  I enjoy cooking. — Мне нравится готовить.
• Глаголы с to + V1: want, decide, hope, plan, promise, forget, would like.
  We decided to stay. — Мы решили остаться.
• После предлога: после at, for, in, without всегда ставится Ving.
  She left without saying a word. — Она ушла, не сказав ни слова.
• Цель (to + V1): отвечает на вопрос «зачем».
  He went out to buy bread. — Он вышел купить хлеба.""",
[(T, """I enjoy ___ in the mountains. # walking # to walk # walk
We decided ___ a taxi. # to take # taking # take
She is good at ___ maps. # drawing # to draw # draw
He wants ___ a pilot. # to be # being # be
Would you mind ___ the window? # closing # to close # close
They hope ___ us next month. # to visit # visiting # visit
I went to the market ___ some fruit. # to buy # for buy # for to buy
Thank you for ___ me. # helping # to help # help"""),
(Y("Qavsdagi fe'lni -ing yoki to bilan yozing.", "Поставьте глагол в скобках с -ing или с to."), """Have you finished ___ your room? (clean) # cleaning
I'd like ___ a ticket to Urgench. (buy) # to buy
He promised ___ me the money. (give) # to give
She left without ___ goodbye. (say) # saying
We plan ___ a small café. (open) # to open
My sister avoids ___ in the dark. (drive) # driving
I'm learning ___ the guitar. (play) # to play
Keep ___ and you will do it. (try) # trying"""),
(G(), """enjoys / he / cooking / Italian / food # He enjoys cooking Italian food
want / do / you / to / dance / ? # Do you want to dance
to / I / forgot / lock / the door # I forgot to lock the door
interested / is / she / in / painting # She is interested in painting
stop / please / shouting # Please stop shouting|Stop shouting, please
hope / we / to / see / you / soon # We hope to see you soon""")]),

("Majhul nisbat: hozirgi va o'tgan", "Пассив: настоящее и прошедшее", ["passive-basic"],
"""• Hozirgi zamon (am / is / are + V3): ishni kim qilgani emas, nima bo'lgani muhim.
  Rice is grown in Khorezm. — Xorazmda sholi yetishtiriladi.
• O'tgan zamon (was / were + V3): bir narsa uchun was, bir nechtasi uchun were.
  The bridge was built in 1960. — Ko'prik 1960-yilda qurilgan.
• Kim qilgani (by + ega): bajaruvchini aytish kerak bo'lsa, by qo'yiladi.
  The song was written by a student. — Qo'shiqni bir talaba yozgan.
• So'roq: am, is, are, was, were gap boshiga chiqadi.
  Is English spoken here? — Bu yerda inglizcha gaplashiladimi?""",
"""• Настоящее время (am / is / are + V3): важно, что происходит, а не кто это делает.
  Rice is grown in Khorezm. — В Хорезме выращивают рис.
• Прошедшее время (was / were + V3): was для одного предмета, were для нескольких.
  The bridge was built in 1960. — Мост построили в 1960 году.
• Кто сделал (by + исполнитель): если нужно назвать исполнителя, ставится by.
  The song was written by a student. — Песню написал студент.
• Вопрос: am, is, are, was, were выходят в начало.
  Is English spoken here? — Здесь говорят по-английски?""",
[(T, """This cheese ___ in Switzerland. # is made # makes # is making
The letters ___ yesterday. # were sent # was sent # sent
Rice ___ in many Asian countries. # is grown # are grown # is grow
The song was written ___ a student. # by # from # with
___ the windows cleaned every week? # Are # Do # Is
The bridge ___ in 1960. # was built # built # is built
My bike ___ last night. # was stolen # stole # were stolen
English ___ spoken here. # is # does # has"""),
(Y("Qavsdagi fe'lni majhul nisbatda, hozirgi yoki o'tgan zamonda yozing.", "Поставьте глагол в скобках в пассив, в настоящем или прошедшем времени."), """Coffee ___ in Brazil. (grow) # is grown
This house ___ in 1890. (build) # was built
The rooms ___ every day. (clean) # are cleaned
The Mona Lisa ___ by Leonardo da Vinci. (paint) # was painted
These photos ___ last summer. (take) # were taken
Cotton ___ in Uzbekistan every autumn. (pick) # is picked
Two people ___ in the accident yesterday. (hurt) # were hurt
The gates ___ at nine every evening. (lock) # are locked"""),
(G(), """made / is / paper / from / wood # Paper is made from wood
was / by / the song / written / a student # The song was written by a student
invited / not / we / were # We were not invited
are / where / these cars / made / ? # Where are these cars made
the window / broken / was / yesterday # The window was broken yesterday|Yesterday the window was broken
is / this / word / how / spelled / ? # How is this word spelled""")]),

("who, which, that, where, whose", "who, which, that, where, whose", ["relative"],
"""• Qaysi so'z nima uchun
So'z | Nimaga ishlatiladi
who | odamga
which | narsa va hayvonga
that | odamga ham, narsaga ham
where | joyga
whose | egalikka
• Ikki gapni bitta qilish: bog'lovchi so'z o'zi izohlayotgan otdan keyin turadi.
  The man who lives next door is a pilot. — Qo'shni uyda yashaydigan kishi uchuvchi.
  This is the town where I was born. — Bu men tug'ilgan shahar.
• whose: undan keyin darrov ot keladi.
  I know a girl whose father is a chef. — Otasi oshpaz bo'lgan bir qizni taniyman.""",
"""• Какое слово для чего
Слово | Для чего
who | для людей
which | для предметов и животных
that | и для людей, и для предметов
where | для места
whose | для принадлежности
• Два предложения в одно: связующее слово стоит сразу после существительного, которое оно поясняет.
  The man who lives next door is a pilot. — Человек, который живёт рядом, лётчик.
  This is the town where I was born. — Это город, где я родился.
• whose: сразу после него идёт существительное.
  I know a girl whose father is a chef. — Я знаю девочку, чей отец повар.""",
[(T, """The man ___ lives next door is a pilot. # who # which # where
This is the town ___ I was born. # where # which # who
I've lost the pen ___ you gave me. # that # who # where
A vet is a person ___ helps sick animals. # who # which # whose
The girl ___ brother is in my class plays the piano. # whose # who # which
The film ___ we saw was boring. # which # who # where
A library is a place ___ you can borrow books. # where # which # who
The people ___ work here are very kind. # who # which # whose"""),
(Y("who, which, where yoki whose yozing.", "Впишите who, which, where или whose."), """The dress ___ she bought is too long. # which|that
That is the school ___ my mother teaches. # where
Do you know the woman ___ is talking to Kamol? # who|that
He is the boy ___ bike was stolen. # whose
I like stories ___ have a happy ending. # which|that
The café ___ we met is closed now. # where
The doctor ___ helped me was young. # who|that
Show me the key ___ opens this box. # which|that"""),
(G(), """the girl / this / is / who / won # This is the girl who won
the cake / I / you / like / made / that # I like the cake that you made|You like the cake that I made
a hotel / we / found / which / was / cheap # We found a hotel which was cheap
is / where / this / the house / he / lived # This is the house where he lived
the man / who / called / is / here # The man who called is here
know / I / a boy / whose / father / flies / planes # I know a boy whose father flies planes""")]),

("Ravish, too va enough", "Наречия, too и enough", ["adverbs"],
"""• Ravish yasash (sifat + ly): ish qanday bajarilishini aytadi. Oxiridagi y harfi i ga aylanadi.
  She speaks slowly. — U sekin gapiradi.
  He smiled happily. — U xursand jilmaydi.
• Alohida shakllar
Sifat | Ravish
good | well
fast | fast
hard | hard
late | late
• too: haddan ortiq degani, sifat yoki ravishdan oldin turadi.
  This tea is too hot. — Bu choy haddan tashqari issiq.
• enough: yetarli degani, sifatdan keyin, otdan oldin turadi.
  He is old enough to drive. — U mashina haydashga yoshi yetgan.
  We have enough bread. — Nonimiz yetarli.""",
"""• Как образуется наречие (прилагательное + ly): оно говорит, как выполняется действие. Конечная y меняется на i.
  She speaks slowly. — Она говорит медленно.
  He smiled happily. — Он радостно улыбнулся.
• Особые формы
Прилагательное | Наречие
good | well
fast | fast
hard | hard
late | late
• too: значит «слишком», стоит перед прилагательным или наречием.
  This tea is too hot. — Этот чай слишком горячий.
• enough: значит «достаточно», стоит после прилагательного, но перед существительным.
  He is old enough to drive. — Он достаточно взрослый, чтобы водить.
  We have enough bread. — У нас достаточно хлеба.""",
[(T, """He drives very ___. # carefully # careful # care
She is a ___ singer. # good # well # goodly
They played ___ and won the match. # well # good # goodly
This soup is ___ hot. I can't eat it. # too # enough # to
He isn't old ___ to drive. # enough # too # very
They worked ___ all day, so they are tired. # hard # hardly # harden
You speak too ___. I can't follow you. # fast # fastly # faster
There isn't ___ milk for everybody. # enough # too # many"""),
(Y("Qavsdagi sifatdan ravish yasang.", "Образуйте наречие от прилагательного в скобках."), """The children are playing ___. (quiet) # quietly
She opened the box ___. (slow) # slowly
He answered all the questions ___. (easy) # easily
You speak English very ___. (good) # well
They arrived ___ because of the snow. (late) # late
The old man smiled ___. (happy) # happily
Please listen ___. (careful) # carefully
It rained ___ last night. (heavy) # heavily"""),
(G(), """fast / he / too / drives # He drives too fast
is / she / tall / enough # She is tall enough
speak / please / more / slowly # Please speak more slowly|Speak more slowly, please
very / the team / played / badly # The team played very badly
not / this room / big / is / enough # This room is not big enough
can / how / fast / you / run / ? # How fast can you run""")]),

("a / an / the, a few, a little", "a / an / the, a few, a little", ["articles", "countable"],
"""• a yoki an: narsa birinchi marta aytilganda yoki kasb haqida gapirilganda.
  My aunt is a dentist. — Xolam tish shifokori.
• the: qaysi narsa ekani ma'lum bo'lsa, yagona bo'lsa yoki eng zo'r shakl bilan.
  I bought a hat. The hat is blue. — Shlyapa oldim. U ko'k rangda.
  It is the best film of the year. — Bu yilning eng zo'r filmi.
• Oz-moz degani
Ibora | Qanday ot bilan
a few | sanaladigan ot, a few eggs
a little | sanalmaydigan ot, a little milk
many | sanaladigan ot, many people
much | sanalmaydigan ot, much time""",
"""• a или an: когда предмет называется впервые или речь о профессии.
  My aunt is a dentist. — Моя тётя стоматолог.
• the: когда ясно, о чём речь, когда предмет единственный или в превосходной степени.
  I bought a hat. The hat is blue. — Я купил шляпу. Она синяя.
  It is the best film of the year. — Это лучший фильм года.
• Как сказать «немного»
Выражение | С каким существительным
a few | исчисляемое, a few eggs
a little | неисчисляемое, a little milk
many | исчисляемое, many people
much | неисчисляемое, much time""",
[(T, """___ sun rises in the east. # The # A # An
I bought a shirt and a hat. ___ shirt was cheap. # The # A # An
What is ___ capital of Japan? # the # a # an
We have ___ eggs, enough for an omelette. # a few # a little # much
There is ___ sugar in my tea. # a little # a few # many
How ___ luggage have you got? # much # many # few
She is ___ best student in the class. # the # a # an
He is ___ honest man. # an # a # some"""),
(Y("a, an yoki the yozing.", "Впишите a, an или the."), """Can you close ___ door, please? # the
There was ___ elephant in the street this morning! # an
My father is ___ electrician. # an
___ moon looks beautiful tonight. # The
We live in ___ small flat. # a
It is ___ longest river in the country. # the
There is a cat in the garden. ___ cat is black. # The
I brush my teeth twice ___ day. # a"""),
(G(), """few / I / a / have / friends / here # I have a few friends here
a / little / we / need / more / time # We need a little more time
is / the / what / price / ? # What is the price
there / much / isn't / water # There isn't much water
how / people / many / came / ? # How many people came
the / radio / I / listen / to / often # I often listen to the radio|I listen to the radio often""")]),

("Bog'lovchilar: because, so, although", "Союзы: because, so, although", ["linkers"],
"""• Sabab va natija: because sababni, so natijani bildiradi.
  I stayed at home because I was ill. — Kasal bo'lganim uchun uyda qoldim.
  I was ill, so I stayed at home. — Kasal edim, shuning uchun uyda qoldim.
• Qarama-qarshilik: but o'rtada turadi, although gap boshida ham kelishi mumkin. Ikkalasi birga ishlatilmaydi.
  Although it was cold, we went out. — Sovuq bo'lsa ham, tashqariga chiqdik.
• Vaqt: before oldin, after keyin, until gacha degani.
  Wait here until I come back. — Men qaytguncha shu yerda kuting.
• Maqsad (so that + gap): nima uchun degan savolga javob beradi.
  Write it down so that you don't forget. — Unutmasligingiz uchun yozib qo'ying.""",
"""• Причина и следствие: because вводит причину, so вводит следствие.
  I stayed at home because I was ill. — Я остался дома, потому что болел.
  I was ill, so I stayed at home. — Я болел, поэтому остался дома.
• Противопоставление: but стоит в середине, although может стоять в начале. Вместе они не используются.
  Although it was cold, we went out. — Хотя было холодно, мы вышли.
• Время: before до, after после, until до тех пор, пока.
  Wait here until I come back. — Жди здесь, пока я не вернусь.
• Цель (so that + предложение): отвечает на вопрос «зачем».
  Write it down so that you don't forget. — Запиши, чтобы не забыть.""",
[(T, """I was tired, ___ I went to bed early. # so # because # although
She passed the exam ___ she studied hard. # because # so # but
___ it was raining, we went for a walk. # Although # But # So
He is rich, ___ he isn't happy. # but # so # because
Wash your hands ___ you eat. # before # so # but
I'll wait here ___ you come back. # until # so # although
We took a map ___ we wouldn't get lost. # so that # because # but
The room was dark, ___ I turned on the light. # so # because # although"""),
(Y("so, because, but, although, before yoki after yozing.", "Впишите so, because, but, although, before или after."), """I can't buy it ___ I have no money. # because
The shop was closed, ___ we went home. # so
I like tea, ___ I don't like coffee. # but
___ he was very ill, he still went to work. # Although
Turn off the light ___ you leave the room. # before
He missed the bus, ___ he was late. # so
First we ate, then we paid. We paid ___ we ate. # after
She is wearing a coat ___ it is cold. # because"""),
(G(), """home / because / I / stayed / was / I / ill # I stayed home because I was ill|Because I was ill, I stayed home
it / is / small / but / comfortable # It is small but comfortable|It is comfortable but small
cold / was / it / so / we / left # It was cold, so we left
call / me / before / you / leave # Call me before you leave|Before you leave, call me
although / he / is / old / he / runs / fast # Although he is old, he runs fast|He runs fast although he is old
after / lunch / we / played / football # After lunch, we played football|We played football after lunch""")]),
]
