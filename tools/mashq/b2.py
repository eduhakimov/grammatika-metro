# -*- coding: utf-8 -*-
"""B2 daraja mashqlari. Matn, misol va savollar shu sayt uchun noldan yozilgan, darslikdan olinmagan. Format: a1.py ga qarang."""
from a1 import T, Y, G

U = [
("Past Perfect Continuous va Past Perfect", "Past Perfect Continuous и Past Perfect", ["past-perf-cont", "past-perfect"],
"""• Natija yoki tugagan ish (had + V3): o'tmishdagi bir voqeadan oldin ish bajarib bo'lingan.
  The train had left before we arrived. — Biz yetib kelgunimizcha poyezd ketib bo'lgan edi.
• Jarayon va davomiylik (had been + Ving): ish o'sha paytgacha qancha davom etgani muhim.
  She had been waiting for an hour when he came. — U kelganda, qiz bir soatdan beri kutayotgan edi.
• O'tmishdagi holat sababi: ko'zga ko'ringan izni oldingi jarayon bilan tushuntiramiz.
  His clothes were dirty because he had been painting. — Kiyimi kir edi, chunki u bo'yoqchilik qilayotgan edi.
• Son va holat fe'llari: necha marta degan ma'noda hamda know, be, have kabi fe'llar bilan had + V3 keladi.
  I had read it twice by then. — O'sha paytgacha uni ikki marta o'qigan edim.""",
"""• Результат или завершённое действие (had + V3): к определённому моменту прошлого оно уже закончилось.
  The train had left before we arrived. — Поезд ушёл до того, как мы приехали.
• Процесс и длительность (had been + Ving): важно, сколько действие продолжалось к тому моменту.
  She had been waiting for an hour when he came. — Когда он пришёл, она ждала уже час.
• Причина состояния в прошлом: видимый след объясняем предшествующим процессом.
  His clothes were dirty because he had been painting. — Его одежда была грязной, потому что он красил.
• Количество и глаголы состояния: если сказано, сколько раз, а также с know, be, have нужно had + V3.
  I had read it twice by then. — К тому времени я прочитал это дважды.""",
[(T, """I was exhausted because I ___ boxes all morning. # had been carrying # have been carrying # am carrying
By the time we got to the station, the train ___. # had left # has left # had been leaving
She ___ the piano for ten years before she gave her first concert. # had been playing # has been playing # is playing
The ground was white. It ___ all night. # had been snowing # has been snowing # snows
How long ___ when the bus finally came? # had you been waiting # have you been waiting # you had been waiting
He ___ the same page three times before he understood it. # had read # had been reading # has read
We ___ him before that day, so nobody recognised him. # had never met # have never met # never meet
Her hands were dirty because she ___ in the garden. # had been working # has been working # has worked"""),
(Y("Qavsdagi fe'lni yozing: davom etgan jarayon uchun Past Perfect Continuous, tugagan ish uchun Past Perfect.", "Впишите глагол в скобках: для длительного процесса Past Perfect Continuous, для завершённого действия Past Perfect."), """My eyes were sore because I ___ at the screen for hours. (stare) # had been staring|'d been staring
When I opened the fridge, I saw that somebody ___ all the yoghurt. (eat) # had eaten|'d eaten
They ___ for two hours when the car broke down. (drive) # had been driving|'d been driving
I didn't go to the cinema with them because I ___ the film twice. (see) # had seen|'d seen
The streets were flooded because it ___ since midnight. (rain) # had been raining|'d been raining
We had to walk home because we ___ the last bus. (miss) # had missed|'d missed
The baby was red in the face because she ___ for twenty minutes. (cry) # had been crying|'d been crying
Before she moved to the city, she ___ a building with more than two floors. (never see) # had never seen|'d never seen"""),
(G(), """been / had / she / crying / all / morning # She had been crying all morning|All morning she had been crying
long / how / had / you / been / waiting / ? # How long had you been waiting
had / the film / started / when / we / arrived # The film had started when we arrived|When we arrived, the film had started|We had arrived when the film started|When the film started, we had arrived
I / flown / had / before / never # I had never flown before
because / tired / he / was / he / had / been / studying # He was tired because he had been studying|Because he had been studying, he was tired
not / they / had / living / been / there / long # They had not been living there long""")]),

("Future Continuous", "Future Continuous", ["fut-cont"],
"""• Kelajakdagi aniq paytda davom etayotgan ish (will be + Ving): o'sha paytda ish ayni qizg'in pallada bo'ladi.
  This time tomorrow I will be flying to Rome. — Ertaga shu paytda Rimga uchib ketayotgan bo'laman.
• Tabiiy borishi bilan yuz beradigan ish: alohida qaror emas, reja yoki odat bo'yicha shunday bo'ladi.
  I'll be passing the shop anyway. — Baribir do'kon yonidan o'taman.
• Boshqaning rejasini muloyim so'rash (Will you be + Ving): iltimosdan oldin qulay savol.
  Will you be using the printer? — Printerdan foydalanasizmi?
• when va while dan keyin: ular bilan will qo'yilmaydi, Present shakli keladi.
  When you arrive, we will be having lunch. — Yetib kelganingizda biz tushlik qilayotgan bo'lamiz.""",
"""• Действие в процессе в определённый момент будущего (will be + Ving): в это время оно будет в самом разгаре.
  This time tomorrow I will be flying to Rome. — Завтра в это время я буду лететь в Рим.
• То, что произойдёт само собой: это не новое решение, а обычный ход дел или план.
  I'll be passing the shop anyway. — Я всё равно буду проходить мимо магазина.
• Вежливый вопрос о планах (Will you be + Ving): удобно спросить перед просьбой.
  Will you be using the printer? — Вы будете пользоваться принтером?
• После when и while: will не ставится, нужна форма Present.
  When you arrive, we will be having lunch. — Когда вы приедете, мы будем обедать.""",
[(T, """Don't call at eight. We ___ dinner. # will be having # were having # have had
This time tomorrow I ___ on a beach. # will be lying # have lain # was lying
At ten o'clock tonight she ___ to Istanbul. # will be flying # will flying # has flown
___ you be using the car this evening? # Will # Are # Do
You can take my laptop. I ___ it this afternoon. # won't be using # won't using # haven't using
When you arrive, I ___ outside the station. # will be waiting # will waiting # was waiting
In ten years most people ___ electric cars. # will be driving # are driven # will be driven
While you ___ in the sea, I will be working in the office. # are swimming # will be swimming # swam"""),
(Y("Qavsdagi fe'lni Future Continuous shaklida yozing.", "Поставьте глагол в скобках в Future Continuous."), """This time next week we ___ in the mountains. (walk) # will be walking|'ll be walking
Don't phone between two and four. I ___ an exam. (take) # will be taking|'ll be taking
___ us for dinner tonight? (you / join) # Will you be joining
She ___ to the meeting, because she is on holiday. (not come) # won't be coming|will not be coming|'ll not be coming
At midnight the children ___. (sleep) # will be sleeping
Look for me at the airport. I ___ a yellow scarf. (wear) # will be wearing|'ll be wearing
What ___ at this time tomorrow? (you / do) # will you be doing
My brother can't help on Saturday morning because he ___ football then. (play) # will be playing|'ll be playing"""),
(G(), """working / I / be / will / all / night # I will be working all night|All night I will be working
will / what / you / doing / be / at noon / ? # What will you be doing at noon
not / she / will / using / be / the car # She will not be using the car
be / will / they / staying / with us / ? # Will they be staying with us
waiting / be / we / will / for you / outside # We will be waiting for you outside|We will be waiting outside for you
shining / the sun / will / be / when / we / land # The sun will be shining when we land|When we land, the sun will be shining""")]),

("Future Perfect va Future Perfect Continuous", "Future Perfect и Future Perfect Continuous", ["fut-perfect"],
"""• Muddatgacha tugaydigan ish (will have + V3): kelajakdagi bir paytga borib ish bajarib bo'lingan bo'ladi.
  I will have finished by six. — Soat oltigacha tugatib bo'laman.
• Muddatgacha qancha davom etishi (will have been + Ving): odatda for bilan keladi.
  In May I will have been working here for a year. — May oyida bu yerda ishlayotganimga bir yil to'ladi.
• by va until farqi: by muddatdan kechikmay degani, until esa o'sha paytgacha davom etishni bildiradi.
  She will have left by noon. — U tushgacha ketib bo'lgan bo'ladi.
• by the time: undan keyin will emas, Present Simple turadi.
  By the time you come, I will have cooked dinner. — Siz kelguningizcha kechki ovqatni pishirib qo'yaman.""",
"""• Действие, которое завершится к сроку (will have + V3): к моменту в будущем оно уже будет выполнено.
  I will have finished by six. — К шести я уже закончу.
• Сколько действие продлится к сроку (will have been + Ving): обычно вместе с for.
  In May I will have been working here for a year. — В мае будет год, как я здесь работаю.
• Разница между by и until: by значит «не позже», until значит «до тех пор» и требует длительного действия.
  She will have left by noon. — К полудню она уже уедет.
• by the time: после него стоит Present Simple, а не will.
  By the time you come, I will have cooked dinner. — К вашему приходу я приготовлю ужин.""",
[(T, """By the end of this month I ___ three books. # will have read # will have been read # have read
She ___ the report by Friday, so you can have it on Saturday. # will have finished # will have been finished # has finished
By next June they ___ here for twenty years. # will have been living # will be living # have been living
___ you have finished by six o'clock? # Will # Are # Do
Hurry up! The film ___ by the time we get there. # will have started # has started # had started
By the time he ___ fifty, he will have visited forty countries. # is # will be # was
This December we ___ married for ten years. # will have been # have been # had been
The bank is closed, so I ___ the money by tomorrow. # won't have received # haven't received # don't receive"""),
(Y("Qavsdagi fe'lni Future Perfect yoki Future Perfect Continuous shaklida yozing.", "Поставьте глагол в скобках в Future Perfect или Future Perfect Continuous."), """By eight o'clock I ___ all the dishes. (wash) # will have washed|'ll have washed
Next month she ___ here for five years. (work) # will have been working|'ll have been working|will have worked|'ll have worked
The workers ___ the new bridge by autumn. (build) # will have built
By noon we ___ for six hours without a break. (drive) # will have been driving|'ll have been driving|will have driven|'ll have driven
Don't come at five. I ___ my work by then. (not finish) # won't have finished|will not have finished|'ll not have finished
By the time you wake up, we ___ the city. (leave) # will have left|'ll have left
In an hour he ___ that old bike for a whole day! (repair) # will have been repairing|'ll have been repairing
How many words ___ by the end of the course? (you / learn) # will you have learned|will you have learnt"""),
(G(), """have / by / will / left / midnight / they # They will have left by midnight|By midnight they will have left
cooked / she / have / will / dinner / by seven # She will have cooked dinner by seven|By seven she will have cooked dinner
not / will / we / have / eaten / by then # We will not have eaten by then|By then we will not have eaten
have / will / you / finished / by Monday / ? # Will you have finished by Monday
been / I / will / have / teaching / for a year / in May # In May I will have been teaching for a year|I will have been teaching for a year in May
how / far / they / will / have / walked / by evening / ? # How far will they have walked by evening|By evening, how far will they have walked""")]),

("Shart gap: Third Conditional", "Условие: Third Conditional", ["cond-3"],
"""• Bo'lmagan o'tmish (If + had + V3, would have + V3): endi o'zgartirib bo'lmaydigan voqeani boshqacha tasavvur qilamiz.
  If I had seen you, I would have stopped. — Sizni ko'rganimda, to'xtagan bo'lardim.
• Inkor (hadn't / wouldn't have + V3): inkor gap aslida ish bo'lganini bildiradi.
  If he hadn't fallen, he would have won. — U yiqilmaganida, yutgan bo'lardi.
• Ishonch darajasi: would have aniq natija, might have ehtimol, could have imkoniyat.
  We might have won. — Balki yutgan bo'lardik.
• Ko'p uchraydigan xato: if qismida would have ishlatilmaydi.
  If you had asked, I would have helped. — So'raganingizda, yordam bergan bo'lardim.""",
"""• Прошлое, которого не было (If + had + V3, would have + V3): представляем иначе то, что уже нельзя изменить.
  If I had seen you, I would have stopped. — Если бы я вас увидел, я бы остановился.
• Отрицание (hadn't / wouldn't have + V3): отрицательная форма говорит о том, что на самом деле это случилось.
  If he hadn't fallen, he would have won. — Если бы он не упал, он бы выиграл.
• Степень уверенности: would have даёт точный результат, might have вероятность, could have возможность.
  We might have won. — Может быть, мы бы и выиграли.
• Частая ошибка: в части с if не ставится would have.
  If you had asked, I would have helped. — Если бы вы попросили, я бы помог.""",
[(T, """If I ___ about the traffic, I would have left earlier. # had known # have known # would have known
If she had set an alarm, she ___ the flight. # wouldn't have missed # wouldn't missed # won't have missed
We would have got wet if we ___ an umbrella. # hadn't taken # haven't taken # wouldn't have taken
If they ___ harder, they might have won. # had trained # would have trained # have trained
What ___ if the brakes had failed? # would have happened # would happened # had happened
The soup would have tasted better if you ___ less salt. # had added # would have added # have added
___ you have come if I had invited you? # Would # Had # Did
He ___ his finger if he had been more careful. # wouldn't have cut # hadn't cut # won't have cut"""),
(Y("Qavsdagi fe'lni Third Conditional shaklida yozing: had + V3 yoki would have + V3.", "Поставьте глагол в скобках в форму Third Conditional: had + V3 или would have + V3."), """If we ___ the map, we wouldn't have got lost. (check) # had checked|'d checked
If you had asked me, I ___ you the money. (lend) # would have lent|'d have lent
The plants wouldn't have died if somebody ___ them. (water) # had watered|'d watered
If the road had been clear, we ___ on time. (arrive) # would have arrived|'d have arrived
If he ___ so loudly, the baby wouldn't have woken up. (not laugh) # hadn't laughed|had not laughed|'d not laughed
If the tickets had been cheaper, they ___ to the concert. (go) # would have gone|'d have gone
I ___ the book if I had known the ending. (not buy) # wouldn't have bought|would not have bought|'d not have bought
If you ___ me in time, I would have burnt my hand. (not warn) # hadn't warned|had not warned|'d not warned"""),
(G(), """seen / if / I / had / you / I / would / have / stopped # If I had seen you, I would have stopped|I would have stopped if I had seen you|If I had stopped, I would have seen you|I would have seen you if I had stopped
passed / she / would / have / if / she / had / studied # She would have passed if she had studied|If she had studied, she would have passed|She would have studied if she had passed|If she had passed, she would have studied
have / what / would / you / said / ? # What would you have said
would / they / have / not / come / by bus # They would not have come by bus
fun / it / have / been / would / if / you / had / come # It would have been fun if you had come|If you had come, it would have been fun|You would have come if it had been fun|If it had been fun, you would have come
fallen / if / he / had not / he / would have / won # If he had not fallen, he would have won|He would have won if he had not fallen|If he had not won, he would have fallen|He would have fallen if he had not won""")]),

("Aralash shart gaplar, unless, provided that, as long as", "Смешанные условия, unless, provided that, as long as", ["cond-2", "cond-3"],
"""• O'tgan sabab, hozirgi natija (If + had + V3, would + V1): ish avval bo'lgan, ta'siri hozir seziladi.
  If I had saved money, I would have a car now. — Pul yig'ganimda, hozir mashinam bo'lardi.
• Doimiy holat, o'tgan natija (If + V2, would have + V3): odamning fe'li yoki holati o'sha paytga ham ta'sir qilgan.
  If I were braver, I would have told him. — Dadilroq bo'lganimda, unga aytgan bo'lardim.
• Shart bildiruvchi so'zlar
So'z | Ma'nosi
unless | agar ... bo'lmasa
provided that | shu shart bilanki
as long as | agar, shu shart bilan
• Bu so'zlardan keyin will emas, Present Simple keladi. unless dan keyin fe'l inkor qilinmaydi.
  I won't go unless you come with me. — Siz men bilan bormasangiz, men ham bormayman.""",
"""• Причина в прошлом, результат сейчас (If + had + V3, would + V1): событие уже произошло, а последствия видны теперь.
  If I had saved money, I would have a car now. — Если бы я накопил денег, сейчас у меня была бы машина.
• Постоянное качество, результат в прошлом (If + V2, would have + V3): характер или состояние повлияли и на тот случай.
  If I were braver, I would have told him. — Будь я смелее, я бы ему сказал.
• Слова, вводящие условие
Слово | Значение
unless | если не
provided that | при условии, что
as long as | при условии, что; пока
• После этих слов стоит Present Simple, а не will. После unless глагол не отрицается.
  I won't go unless you come with me. — Я не пойду, если вы не пойдёте со мной.""",
[(T, """If I had slept well, I ___ so tired now. # wouldn't be # wouldn't have been # won't be
If she ___ afraid of heights, she would have come up the tower with us. # weren't # isn't # wouldn't be
You can borrow my bike ___ you bring it back tonight. # as long as # unless # otherwise
We'll miss the start ___ we take a taxi. # unless # provided that # as long as
If he ___ that job, he would be living abroad now. # had accepted # has accepted # would accept
If you had charged your phone, it ___ flat now. # wouldn't be # hadn't been # wouldn't have been
The picnic will go ahead ___ the weather stays dry. # provided that # unless # otherwise
If I knew how to swim, I ___ into the water with you yesterday. # would have jumped # will jump # had jumped"""),
(Y("Qavsdagi fe'lning mos shaklini yozing. Kerak bo'lsa, would qo'shing.", "Впишите нужную форму глагола в скобках. Если нужно, добавьте would."), """If you had taken the medicine, you ___ better now. (feel) # would feel|'d feel|would be feeling|'d be feeling
If he ___ a more patient person, he wouldn't have shouted at them yesterday. (be) # were|was|had been|'d been
If we ___ the house last year, we would have no home now. (sell) # had sold|'d sold
I won't tell anyone unless you ___ me to. (ask) # ask
You can stay here as long as you ___ any noise. (not make) # don't make|do not make
If she had learned Spanish at school, she ___ able to talk to them now. (be) # would be|'d be
If I ___ so much coffee last night, I wouldn't have a headache now. (not drink) # hadn't drunk|had not drunk|'d not drunk
The car will last for years provided that you ___ after it. (look) # look"""),
(G(), """unless / hurry / you / we / will / be / late # We will be late unless you hurry|Unless you hurry, we will be late|You will be late unless we hurry|Unless we hurry, you will be late
provided that / you / can go / you / call me # You can go provided that you call me|Provided that you call me, you can go
had / if / I / saved / money / I / would / be / rich now # If I had saved money, I would be rich now|I would be rich now if I had saved money
it / as long as / is / quiet / I / can / work / here # I can work here as long as it is quiet|As long as it is quiet, I can work here|I can work as long as it is quiet here|As long as it is quiet here, I can work
were / she / if / careful / she / would not / have / broken / it # If she were careful, she would not have broken it|She would not have broken it if she were careful
here / he / would / be / if / he / had / caught / the train # He would be here if he had caught the train|If he had caught the train, he would be here""")]),

("I wish va If only: afsus va norozilik", "I wish и If only: сожаление и недовольство", ["wish"],
"""• O'tmishdan afsus (wish + had + V3): bo'lib o'tgan ishni o'zgartirgimiz keladi.
  I wish I had listened to you. — Afsus, gapingizga quloq solmagan ekanman.
• Norozilik yoki orzu (wish + would + V1): boshqa odam yoki vaziyat o'zgarishini istaymiz.
  I wish he would stop shouting. — Qaniydi, u baqirishni bas qilsa.
• If only: ma'nosi shu, faqat hissiyot kuchliroq.
  If only we had taken a map! — Qaniydi, xarita olgan bo'lsak!
• Cheklov: I wish I would deyilmaydi. O'zimiz haqimizda could yoki o'tgan zamon ishlatiladi.
  I wish I could sing. — Qaniydi, qo'shiq ayta olsam.""",
"""• Сожаление о прошлом (wish + had + V3): хочется изменить то, что уже произошло.
  I wish I had listened to you. — Жаль, что я вас не послушал.
• Недовольство или желание (wish + would + V1): хотим, чтобы изменился другой человек или ситуация.
  I wish he would stop shouting. — Хоть бы он перестал кричать.
• If only: смысл тот же, но эмоция сильнее.
  If only we had taken a map! — Если бы мы только взяли карту!
• Ограничение: I wish I would не говорят. О себе используют could или прошедшее время.
  I wish I could sing. — Жаль, что я не умею петь.""",
[(T, """I wish I ___ that old coat. I need it now. # hadn't thrown away # didn't throw away # haven't thrown away
I wish the neighbours ___ that noise. I can't sleep. # would stop # will stop # stop
If only we ___ a hotel in advance! Now everything is full. # had booked # would book # have booked
She wishes she ___ medicine at university, but she chose law. # had studied # has studied # would study
I wish you ___ your wet shoes on the carpet. You do it every day! # wouldn't leave # won't leave # don't leave
If only it ___ raining! We want to go out. # would stop # will stop # stops
He wishes he ___ his car last year. He misses it. # hadn't sold # didn't sell # wouldn't sell
I wish I ___ to your advice yesterday. # had listened # would listen # have listened"""),
(Y("Qavsdagi fe'lni yozing: o'tmishdan afsus uchun had + V3, norozilik yoki istak uchun would + V1.", "Впишите глагол в скобках: для сожаления о прошлом had + V3, для недовольства или желания would + V1."), """I wish I ___ so much at the wedding. Now my stomach hurts. (not eat) # hadn't eaten|had not eaten|'d not eaten
I wish you ___ me when I'm speaking. It's rude! (not interrupt) # wouldn't interrupt|would not interrupt|'d not interrupt
If only I ___ the door before I left home! (lock) # had locked|'d locked
I wish the bus ___. We've been standing here for ages. (come) # would come
My parents wish they ___ English when they were young. (learn) # had learned|had learnt|'d learned|'d learnt
If only someone ___ that phone! It won't stop ringing. (answer) # would answer|'d answer
Kamola wishes she ___ her hair so short last week. (not cut) # hadn't cut|had not cut|'d not cut
I wish he ___ his music down. It's too loud. (turn) # would turn|'d turn"""),
(G(), """met / wish / I / I / had / her / earlier # I wish I had met her earlier
only / if / you / told / had / me # If only you had told me|If you had only told me
would / I / it / wish / snow # I wish it would snow
wishes / he / he / not / had / said / a word # He wishes he had not said a word|He wishes he had said not a word
they / wish / they / bought / had / a bigger / house # They wish they had bought a bigger house
wish / you / I / would / not / drive / so / fast # I wish you would not drive so fast|You wish I would not drive so fast""")]),

("must have, can't have, should have, might have", "must have, can't have, should have, might have", ["may-might", "should"],
"""• O'tmish haqida xulosa va baho (modal + have + V3)
Shakl | Ma'nosi
must have + V3 | aniq shunday bo'lgan
can't have + V3 | bunday bo'lishi mumkin emas
might have + V3 | balki shunday bo'lgandir
should have + V3 | shunday qilish kerak edi
shouldn't have + V3 | bunday qilmaslik kerak edi
• Mantiqiy xulosa: dalil bo'lsa, must have; dalil aksini ko'rsatsa, can't have.
  The lights are off. They must have gone to bed. — Chiroqlar o'chiq. Uxlagani yotishgan bo'lsa kerak.
• Tanbeh yoki afsus: should have ish qilinmaganini, shouldn't have esa bekorga qilinganini bildiradi.
  You should have told me. — Menga aytishingiz kerak edi.
• Ehtimol: might have o'rnida may have va could have ham keladi.
  She might have missed the bus. — U avtobusga ulgurmagan bo'lishi mumkin.""",
"""• Вывод и оценка прошлого (modal + have + V3)
Форма | Значение
must have + V3 | наверняка так и было
can't have + V3 | не может быть, чтобы так было
might have + V3 | возможно, так было
should have + V3 | нужно было так сделать
shouldn't have + V3 | не нужно было так делать
• Логический вывод: если факты говорят «да», берём must have; если «нет», берём can't have.
  The lights are off. They must have gone to bed. — Свет не горит. Наверное, они легли спать.
• Упрёк или сожаление: should have говорит о том, чего не сделали, а shouldn't have о том, что сделали зря.
  You should have told me. — Вам следовало мне сказать.
• Вероятность: вместо might have подходят также may have и could have.
  She might have missed the bus. — Возможно, она опоздала на автобус.""",
[(T, """The lights are off and nobody is answering. They ___ out. # must have gone # can't have gone # should have gone
You ___ told me you were vegetarian! I've cooked meat. # should have # must have # can't have
I'm not sure where my glasses are. I ___ them in the café. # might have left # can't have left # should have left
She ___ that heavy wardrobe alone. It's impossible! # can't have moved # must have moved # should have moved
The ground is wet. It ___ in the night. # must have rained # must rain # can't have rained
What a waste of money! We ___ a taxi. The station was only two minutes away. # shouldn't have taken # can't have taken # must have taken
He ___ my message yet. He always replies at once. # can't have seen # must have seen # shouldn't have seen
Why isn't Laziz here? I don't know. He ___ the bus. # may have missed # may miss # can't have missed"""),
(Y("must, can't, should, shouldn't yoki might va qavsdagi fe'lni have + V3 shaklida yozing.", "Впишите must, can't, should, shouldn't или might и глагол в скобках в форме have + V3."), """Only you were in the kitchen, and my sandwich is gone. It ___ you! (be) # must have been
You failed such an easy test. You ___ harder. (study) # should have studied
That ___ Rustam at the market. He's in Japan this week. (be) # can't have been|cannot have been|couldn't have been|could not have been
I'm not sure, but I ___ the oven on. (leave) # might have left|may have left|could have left
What a stupid mistake! I ___ this jumper in hot water. Now it's too small. (wash) # shouldn't have washed|should not have washed
I really don't know where she is. She ___ to the library. (go) # might have gone|may have gone|could have gone
You ___ at him like that. He was only trying to help. (shout) # shouldn't have shouted|should not have shouted
They speak perfect French. I'm sure they ___ in France for a long time. (live) # must have lived|must have been living"""),
(G(), """must / have / she / about / it / forgotten # She must have forgotten about it
should / you / asked / have / me / first # You should have asked me first|You should first have asked me
have / they / might / lost / got # They might have got lost
finished / he / cannot / have / already # He cannot have finished already|He cannot have already finished|He cannot already have finished
not / I / should / have / trusted / him # I should not have trusted him
have / what / could / happened / to / them / ? # What could have happened to them""")]),

("Majhul nisbat: it is said that, modal fe'llar, being done", "Пассив: it is said that, модальные глаголы, being done", ["passive-tenses"],
"""• Umumiy fikr (It is said that + gap): kim aytgani muhim emas, ko'pchilik shunday deydi.
  It is said that he is very rich. — Aytishlaricha, u juda boy.
• Xuddi shu fikr boshqacha (He is said to + V1): o'tmish haqida bo'lsa, to have + V3 keladi.
  He is said to be very rich. — Aytishlaricha, u juda boy.
  She is said to have lived here. — Aytishlaricha, u shu yerda yashagan.
• Modal fe'l bilan (must / can / should + be + V3): qoida va imkoniyatni aytadi.
  The door must be locked. — Eshik qulflanishi shart.
• Ayni paytda bajarilayotgan ish (am / is / are / was / were + being + V3)
  The road is being repaired. — Yo'l ta'mirlanmoqda.""",
"""• Общее мнение (It is said that + предложение): неважно, кто сказал, так говорят многие.
  It is said that he is very rich. — Говорят, что он очень богат.
• Та же мысль по-другому (He is said to + V1): если речь о прошлом, нужно to have + V3.
  He is said to be very rich. — Говорят, он очень богат.
  She is said to have lived here. — Говорят, она здесь жила.
• С модальным глаголом (must / can / should + be + V3): правило или возможность.
  The door must be locked. — Дверь должна быть заперта.
• Действие в процессе (am / is / are / was / were + being + V3)
  The road is being repaired. — Дорогу ремонтируют.""",
[(T, """It ___ that the castle has a secret tunnel. # is said # says # is saying
The painter is said ___ in this house as a child. # to have lived # to be living # that he lived
This form must ___ in black ink. # be completed # complete # been completed
We can't use the gym. It ___ at the moment. # is being cleaned # is cleaning # has cleaned
The new library ___ next spring. # will be opened # was opened # has been opened
When I reached the office, the letter ___. # had already been sent # had already sent # has already been sent
Ostriches ___ to be the fastest birds on land. # are known # know # are knowing
These old photos should ___ in a safe place years ago. # have been put # have put # be putting"""),
(Y("Qavsdagi fe'lning mos shaklini yozing.", "Впишите нужную форму глагола в скобках."), """It ___ that green tea is good for the heart. (believe) # is believed|'s believed
Our street is closed because the road ___ now. (repair) # is being repaired|'s being repaired
Medicines must ___ away from children. (keep) # be kept
The company is said ___ five hundred workers now. (employ) # to employ|to be employing
We ate in the garden while our kitchen ___. (paint) # was being painted
Two men are said ___ the museum last night. (rob) # to have robbed
The results will ___ on Friday morning. (announce) # be announced
Ten old trees in the square ___ since last spring. (cut down) # have been cut down"""),
(G(), """is / it / thought / that / the ring / very / is / old # It is thought that the ring is very old
said / is / she / to / six / speak / languages # She is said to speak six languages
being / the car / washed / is # The car is being washed
be / this / can / done / tomorrow # This can be done tomorrow|Tomorrow this can be done
not / the rules / must / broken / be # The rules must not be broken
believed / they / are / to / in / be / Peru # They are believed to be in Peru""")]),

("have / get something done", "have / get something done", ["passive-tenses"],
"""• Ishni boshqaga qildirish (have + narsa + V3): o'zimiz qilmaymiz, usta yoki mutaxassis bajaradi.
  I had my hair cut. — Sochimni oldirdim.
• So'z tartibi ma'noni o'zgartiradi
Gap | Ma'nosi
I had the car repaired | usta tuzatdi
I had repaired the car | o'zim tuzatgan edim
• Zamon: faqat have o'zgaradi, V3 o'zgarmaydi. Savol va inkorda do, does, did kerak.
  Where do you have your suits made? — Kostyumlaringizni qayerda tiktirasiz?
• get + narsa + V3: ma'nosi shu, og'zaki nutqda ko'proq uchraydi.
  You should get your eyes tested. — Ko'zingizni tekshirtirganingiz ma'qul.
• Ko'ngilsiz voqea: xohishimizsiz bo'lgan ish ham shu qolipda aytiladi.
  She had her bag stolen. — Uning sumkasini o'g'irlab ketishdi.""",
"""• Поручаем дело другому (have + предмет + V3): делаем не сами, а с помощью мастера или специалиста.
  I had my hair cut. — Я подстригся в парикмахерской.
• Порядок слов меняет смысл
Предложение | Значение
I had the car repaired | починил мастер
I had repaired the car | я починил сам
• Время: меняется только have, а V3 остаётся. В вопросе и отрицании нужны do, does, did.
  Where do you have your suits made? — Где вам шьют костюмы?
• get + предмет + V3: смысл тот же, чаще встречается в разговорной речи.
  You should get your eyes tested. — Вам стоит проверить зрение.
• Неприятное событие: так же говорят о том, что случилось против нашей воли.
  She had her bag stolen. — У неё украли сумку.""",
[(T, """I never cut my own hair. I ___ at the salon. # have it cut # have cut it # cut it
We had our roof ___ after the storm. # repaired # repair # repairing
She is having her wedding dress ___ by a local tailor. # made # make # to make
How often do you ___? # have your teeth checked # have checked your teeth # have your teeth check
He ___ his wallet stolen on the bus yesterday. # had # was # did
You should get your eyes ___. # tested # test # to test
I'm going to ___ my passport photo taken tomorrow. # have # be # do
They haven't had the heating ___ yet, so the flat is cold. # fixed # fix # to fix"""),
(Y("Qavsdagi so'zlardan have + narsa + V3 qolipini tuzing. have ni kerakli zamonda yozing.", "Составьте из слов в скобках конструкцию have + предмет + V3. Поставьте have в нужное время."), """My father ___ every Saturday. (have / the car / wash) # has the car washed
We ___ last summer, and now it looks new. (have / the house / paint) # had the house painted
I ___ tomorrow at ten. (have / my hair / cut) # am having my hair cut|'m having my hair cut|will have my hair cut|'ll have my hair cut|am going to have my hair cut|'m going to have my hair cut|will be having my hair cut|'ll be having my hair cut
She ___ yet, so it still doesn't work. (not have / the printer / repair) # hasn't had the printer repaired|has not had the printer repaired|'s not had the printer repaired
You must ___ before the trip. (have / the tyres / check) # have the tyres checked
He ___ in the market last week, so he bought a new one. (have / his phone / steal) # had his phone stolen
Where ___ last year? (you / have / your birthday cake / make) # did you have your birthday cake made
They ___ right now, so we can't go in. (have / new windows / fit) # are having new windows fitted|'re having new windows fitted"""),
(G(), """having / she / is / her / dyed / hair # She is having her hair dyed
get / you / should / your / checked / eyes # You should get your eyes checked
do / where / you / have / your / made / suits / ? # Where do you have your suits made
want / we / to / get / changed / the locks # We want to get the locks changed
have / you / did / tuned / the piano / ? # Did you have the piano tuned
am / I / having / taken / my photo / tomorrow # I am having my photo taken tomorrow|Tomorrow I am having my photo taken""")]),

("Gapni yetkazuvchi fe'llar: suggest, deny, promise, accuse", "Глаголы передачи речи: suggest, deny, promise, accuse", ["rep-statements", "rep-questions"],
"""• Fe'l va undan keyingi shakl
Qolip | Fe'llar
fe'l + Ving | suggest, deny, admit, recommend
fe'l + to + V1 | promise, refuse, offer, agree
fe'l + odam + to + V1 | warn, advise, remind, tell
fe'l + (odam) + predlog + Ving | accuse sb of, apologise for
• suggest: undan keyin to kelmaydi.
  She suggested taking a taxi. — U taksi olishni taklif qildi.
• warn va inkor (not to + V1): biror ishdan ogohlantirish.
  He warned me not to touch it. — U menga bunga tegma, deb ogohlantirdi.
• accuse: ayblanuvchi of dan oldin, ayb of dan keyin turadi.
  They accused him of lying. — Uni yolg'on gapirishda ayblashdi.""",
"""• Глагол и форма после него
Схема | Глаголы
глагол + Ving | suggest, deny, admit, recommend
глагол + to + V1 | promise, refuse, offer, agree
глагол + кого + to + V1 | warn, advise, remind, tell
глагол + (кого) + предлог + Ving | accuse sb of, apologise for
• suggest: после него to не ставится.
  She suggested taking a taxi. — Она предложила взять такси.
• warn с отрицанием (not to + V1): предупреждаем, чего не надо делать.
  He warned me not to touch it. — Он предупредил, чтобы я этого не трогал.
• accuse: человек стоит перед of, а вина после of.
  They accused him of lying. — Его обвинили во лжи.""",
[(T, """Malika suggested ___ a picnic by the lake. # having # to have # to having
The boy denied ___ the window. # breaking # to break # break
She admitted ___ a mistake in the report. # making # to make # make
He promised ___ me with the move. # to help # helping # help
The guide warned us ___ too close to the edge. # not to go # not going # don't go
They accused him ___ lying. # of # for # with
The doctor advised me ___ less salt. # to eat # eating # eat
My uncle apologised ___ forgetting my birthday. # for # of # to"""),
(Y("Qavsdagi fe'lni -ing, to yoki not to bilan yozing.", "Поставьте глагол в скобках с -ing, to или not to."), """The driver denied ___ too fast. (drive) # driving|having driven
She refused ___ the letter. (sign) # to sign
Kamron suggested ___ to the stadium by bus. (go) # going
My neighbour warned me ___ the dog. It bites. (not touch) # not to touch
They accused her of ___ the test answers. (copy) # copying|having copied
He offered ___ us to the airport. (drive) # to drive
The pupil admitted ___ asleep in class. (fall) # falling|having fallen|to falling|to having fallen
She reminded me ___ some milk on the way home. (buy) # to buy"""),
(G(), """to / he / promised / call me / later # He promised to call me later|He later promised to call me
suggested / she / a taxi / taking # She suggested taking a taxi
the money / he / stealing / denied # He denied stealing the money
of / they / me / accused / cheating # They accused me of cheating
to / advised / she / us / early / leave # She advised us to leave early
not / the teacher / told / us / to / worry # The teacher told us not to worry""")]),

("Bilvosita savollar: Could you tell me where...", "Косвенные вопросы: Could you tell me where...", ["questions", "rep-questions"],
"""• Nima uchun kerak: savolni muloyimroq qilish uchun oldiga Could you tell me, Do you know, I wonder kabi kirish qo'yiladi.
  Could you tell me where the bank is? — Bank qayerdaligini aytib yubora olasizmi?
• So'z tartibi (savol so'zi + ega + fe'l): ichki qismda oddiy gapdagi tartib saqlanadi, do, does, did tushib qoladi.
  Do you know when the shop opens? — Do'kon qachon ochilishini bilasizmi?
• Ha yoki yo'q savoli: if yoki whether bilan ulanadi.
  I wonder if he is at home. — U uydamikan?
• Tinish belgisi: kirish qismi savol bo'lsa, so'roq belgisi, I wonder yoki I'd like to know bo'lsa, nuqta qo'yiladi.
  I'd like to know how much it costs. — Uning narxi qancha ekanini bilmoqchiman.""",
"""• Зачем это нужно: чтобы вопрос звучал вежливее, его начинают с Could you tell me, Do you know, I wonder.
  Could you tell me where the bank is? — Не подскажете, где банк?
• Порядок слов (вопросительное слово + подлежащее + глагол): внутри порядок как в утверждении, do, does, did исчезают.
  Do you know when the shop opens? — Вы не знаете, когда открывается магазин?
• Вопрос «да или нет»: присоединяется с помощью if или whether.
  I wonder if he is at home. — Интересно, дома ли он.
• Знак в конце: если начало само вопрос, ставится вопросительный знак, после I wonder или I'd like to know ставится точка.
  I'd like to know how much it costs. — Я хотел бы узнать, сколько это стоит.""",
[(T, """Could you tell me where ___? # the bank is # is the bank # does the bank
Do you know what time ___? # the shop opens # does the shop open # opens the shop
I wonder why ___ late again. # she is # is she # does she
Can you tell me ___ this seat is taken? # if # do # what
I'd like to know how much ___. # these shoes cost # do these shoes cost # cost these shoes
Do you have any idea where ___ my keys? # I left # did I leave # left I
She asked me where ___ from. # I was # was I # did I
Could you tell me who ___ this picture? # painted # did paint # was painted"""),
(Y("Qavsdagi savolni bilvosita savolga aylantirib, gapni to'ldiring.", "Дополните предложение: превратите вопрос в скобках в косвенный."), """Could you tell me ___? (Where is the lift?) # where the lift is
Do you know ___? (When does the train leave?) # when the train leaves
I wonder ___. (Is he married?) # if he is married|if he's married|whether he is married|whether he's married
Can you tell me ___? (How did you open it?) # how you opened it
I'd like to know ___. (What do they want?) # what they want
Do you remember ___? (Where did we park?) # where we parked
Could you tell me ___? (Does this bus go to the centre?) # if this bus goes to the centre|whether this bus goes to the centre
I have no idea ___. (Who is that man?) # who that man is"""),
(G(), """tell / could / you / me / the exit / where / is / ? # Could you tell me where the exit is
know / do / you / if / speaks / she / Russian / ? # Do you know if she speaks Russian
wonder / I / what / is / he / doing # I wonder what he is doing
old / do / you / know / how / is / this tree / ? # Do you know how old this tree is
me / can / you / tell / closes / when / the museum / ? # Can you tell me when the museum closes
know / I / would / like / to / called / who # I would like to know who called""")]),

("Sifatdoshli birikmalar: the man standing, Having finished", "Причастные обороты: the man standing, Having finished", ["relative"],
"""• Qisqargan aniqlovchi, faol ma'no (ot + Ving): who yoki which va be tushib qoladi.
  The man standing by the door is my uncle. — Eshik yonida turgan kishi amakim.
• Qisqargan aniqlovchi, majhul ma'no (ot + V3): ish otning ustida bajarilgan.
  I like bread baked at home. — Uyda yopilgan nonni yoqtiraman.
• Bir vaqtda yoki sabab (Ving ..., asosiy gap): ikkala qismning egasi bitta bo'lishi shart.
  Walking home, I met Aziza. — Uyga ketayotib, Azizani uchratdim.
  Not knowing the answer, he said nothing. — Javobni bilmagani uchun u indamadi.
• Oldin tugagan ish (Having + V3 ..., asosiy gap): birinchi ish tugagach, ikkinchisi boshlangan.
  Having finished work, she went home. — Ishini tugatgach, u uyga ketdi.""",
"""• Краткое определение, активный смысл (существительное + Ving): who или which и be опускаются.
  The man standing by the door is my uncle. — Мужчина, стоящий у двери, мой дядя.
• Краткое определение, пассивный смысл (существительное + V3): действие совершили над предметом.
  I like bread baked at home. — Я люблю хлеб, испечённый дома.
• Одновременность или причина (Ving ..., главная часть): у обеих частей должно быть одно подлежащее.
  Walking home, I met Aziza. — Идя домой, я встретил Азизу.
  Not knowing the answer, he said nothing. — Не зная ответа, он промолчал.
• Действие, которое закончилось раньше (Having + V3 ..., главная часть): сначала одно, потом другое.
  Having finished work, she went home. — Закончив работу, она пошла домой.""",
[(T, """The woman ___ next to the window is my aunt. # sitting # sits # is sitting
___ her homework, Nilufar went out to play. # Having finished # Having finish # Finished
The bridge ___ in 1890 is still in use. # built # building # was built
___ down the street, I noticed a new bakery. # Walking # Walked # Walk
The letters ___ on the table are for you. # lying # lie # lain
Not ___ the way, we asked a policeman. # knowing # known # know
Anyone ___ to join the club should sign here. # wanting # wants # wanted
Cars ___ in front of the gate will be removed. # parked # park # are parked"""),
(Y("Qavsdagi fe'lni Ving, V3 yoki having + V3 shaklida yozing. Oldin tugagan ish uchun having kerak.", "Поставьте глагол в скобках в форму Ving, V3 или having + V3. Для действия, законченного раньше, нужно having."), """The man ___ a red hat is our coach. (wear) # wearing
All the carpets ___ in this shop are handmade. (sell) # sold|being sold
___ his keys, he couldn't get into the flat. (lose) # Having lost
___ in simple English, the book is easy to read. (write) # Written
___ tired, she went to bed early. (feel) # Feeling
The children ___ in the yard now are my cousins. (play) # playing
___ by the noise, the cat hid under the sofa. (frighten) # Frightened|Having been frightened
___ all their money, they had to go home. (spend) # Having spent"""),
(G(), """singing / the girl / on / the stage / is / Zarina # The girl singing on the stage is Zarina|Zarina is the girl singing on the stage
cooked / food / at home / better / tastes # Food cooked at home tastes better|Food tastes better cooked at home
eaten / having / we / for / went / a walk # Having eaten, we went for a walk|We went for a walk, having eaten
ill / feeling / he / early / left # Feeling ill, he left early|He left early, feeling ill
living / people / here / a school / need # People living here need a school|Living here, people need a school
the news / hearing / smiled / she # Hearing the news, she smiled|She smiled, hearing the news""")]),

("despite, in spite of, however, whereas, otherwise", "despite, in spite of, however, whereas, otherwise", ["linkers"],
"""• Qaysi so'zdan keyin nima keladi
So'z | Ma'nosi | Undan keyin
despite | qaramay | ot yoki Ving
in spite of | qaramay | ot yoki Ving
although | bo'lsa ham | to'liq gap
however | biroq | vergul va yangi gap
whereas | esa, holbuki | to'liq gap
otherwise | aks holda | to'liq gap
• despite va in spite of: of faqat in spite bilan keladi. Gap kerak bo'lsa, the fact that qo'shiladi.
  Despite the rain, we went out. — Yomg'irga qaramay, tashqariga chiqdik.
• however: ikki mustaqil gapni bog'laydi, vergul bilan ajratiladi.
  It was late. However, nobody left. — Kech bo'lgan edi. Biroq hech kim ketmadi.
• whereas ikki narsani solishtiradi, otherwise esa oqibatdan ogohlantiradi.
  Hurry up, otherwise we will be late. — Tezroq bo'ling, aks holda kechikamiz.""",
"""• Что стоит после какого слова
Слово | Значение | Что идёт дальше
despite | несмотря на | существительное или Ving
in spite of | несмотря на | существительное или Ving
although | хотя | целое предложение
however | однако | запятая и новая мысль
whereas | тогда как | целое предложение
otherwise | иначе | целое предложение
• despite и in spite of: of нужно только после in spite. Если дальше предложение, добавляется the fact that.
  Despite the rain, we went out. — Несмотря на дождь, мы вышли.
• however: связывает два самостоятельных предложения и отделяется запятой.
  It was late. However, nobody left. — Было поздно. Однако никто не ушёл.
• whereas сравнивает две вещи, а otherwise предупреждает о последствиях.
  Hurry up, otherwise we will be late. — Поторопитесь, иначе мы опоздаем.""",
[(T, """___ the rain, the match went on. # Despite # Although # However
We enjoyed the trip in ___ of the bad roads. # spite # despite # although
He is very rich. ___, he lives in a tiny flat. # However # Although # Despite
My sister loves the city, ___ I prefer the countryside. # whereas # despite # otherwise
Take a map, ___ you will get lost. # otherwise # whereas # despite
___ feeling nervous, she gave a great speech. # Despite # However # In spite
She went to work ___ the fact that she was ill. # despite # although # however
___ he had a ticket, they didn't let him in. # Although # Despite # However"""),
(Y("despite, spite, however, whereas, otherwise yoki although yozing.", "Впишите despite, spite, however, whereas, otherwise или although."), """___ the high price, the tickets sold out in an hour. # Despite|In spite of
I called three times. ___, nobody answered. # However
He bought the car in ___ of its age. # spite
Write down the number, ___ you'll forget it. # otherwise
My old phone was slow, ___ this one is very fast. # whereas
___ it was midnight, the streets were full of people. # Although
We arrived on time ___ the heavy traffic. # despite|in spite of
The hotel was small. The rooms, ___, were very comfortable. # however"""),
(G(), """the cold / despite / we / swimming / went # Despite the cold, we went swimming|We went swimming despite the cold
spite / in / of / his age / runs / he / well # In spite of his age, he runs well|He runs well in spite of his age
now / leave / otherwise / will / you / be / late # Leave now, otherwise you will be late
however / not / it / was / easy # However, it was not easy|It was not easy, however|It was, however, not easy
am tall / he / whereas / I / is short # I am tall, whereas he is short|Whereas I am tall, he is short|He is short, whereas I am tall|Whereas he is short, I am tall
being / despite / tired / he / working / kept # Despite being tired, he kept working|He kept working despite being tired""")]),

("Inversiya: Never have I, Not only did, Hardly had", "Инверсия: Never have I, Not only did, Hardly had", ["word-order"],
"""• Nima uchun kerak: gap boshiga inkor yoki cheklovchi so'z chiqsa, ta'kid kuchayadi va so'z tartibi savoldagidek bo'ladi.
  Never have I seen such snow. — Umrimda bunday qorni ko'rmaganman.
• Yordamchi fe'l bo'lmasa: do, does yoki did qo'yiladi, asosiy fe'l V1 shaklida qoladi.
  Rarely does he smile. — U kamdan-kam jilmayadi.
• Juft iboralar
Ibora | Davomi
Not only did he ... | but he also ...
Hardly had we ... | when ...
No sooner had we ... | than ...
• Only after, only when, not until: tartib shu so'zlar turgan qismda emas, asosiy gapda o'zgaradi.
  Only when I got home did I see the letter. — Xatni faqat uyga kelganimda ko'rdim.""",
"""• Зачем это нужно: если отрицательное или ограничивающее слово вынести в начало, акцент усиливается, а порядок слов становится как в вопросе.
  Never have I seen such snow. — Никогда в жизни я не видел такого снега.
• Если вспомогательного глагола нет: добавляется do, does или did, а основной глагол остаётся в V1.
  Rarely does he smile. — Он редко улыбается.
• Парные выражения
Выражение | Продолжение
Not only did he ... | but he also ...
Hardly had we ... | when ...
No sooner had we ... | than ...
• Only after, only when, not until: порядок меняется не рядом с этими словами, а в главной части.
  Only when I got home did I see the letter. — Только придя домой, я увидел письмо.""",
[(T, """Never ___ such a beautiful sunset. # have I seen # I have seen # I saw
Not only ___ late, but he also forgot the tickets. # did he arrive # he arrived # did he arrived
Hardly had we sat down ___ the phone rang. # when # than # then
No sooner had she left ___ it started to rain. # than # then # that
Rarely ___ such fresh fish in this town. # do you find # you find # you do find
Under no circumstances ___ this door. # should you open # you should open # you open
Only after the lesson ___ my mistake. # did I notice # I noticed # did I noticed
Little ___ that his friends were planning a party. # did he know # he knew # did he knew"""),
(Y("Qavsdagi so'zlarni teskari tartibda yozing, kerakli yordamchi fe'lni qo'shing.", "Впишите слова в скобках с обратным порядком и нужным вспомогательным глаголом."), """Never in my life ___ such good bread as this. (I / taste) # have I tasted
Not only ___ the piano, but she also writes songs. (she / play) # does she play
Hardly ___ the door when the dog ran out. (I / open) # had I opened
No sooner ___ home than the lights went out. (we / get) # had we got|had we gotten
Seldom ___ television these days. (they / watch) # do they watch
Not until the next morning ___ the letter. (he / find) # did he find
Only when I got home ___ that my bag was open. (I / realise) # did I realise|did I realize
At no time last night ___ the building. (the guard / leave) # did the guard leave"""),
(G("So'zlardan inversiyali gap tuzing. Gapni never, rarely, not only, hardly, no sooner yoki only then bilan boshlang.", "Составьте предложение с инверсией. Начните его с never, rarely, not only, hardly, no sooner или only then."), """I / have / never / so / been / happy # Never have I been so happy
does / rarely / eat / she / meat # Rarely does she eat meat
only / not / he / did / sing / but / he / danced / also # Not only did he sing, but he also danced
had / hardly / I / asleep / fallen / when / rang / the alarm # Hardly had I fallen asleep when the alarm rang
sooner / no / we / had / eaten / he / than / arrived # No sooner had we eaten than he arrived
then / only / they / did / the danger / understand # Only then did they understand the danger""")]),
]
