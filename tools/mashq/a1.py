# -*- coding: utf-8 -*-
"""A1 daraja mashqlari. Matn, misol va savollar shu sayt uchun noldan yozilgan, darslikdan olinmagan.

Tanlash:  gap ___ # to'g'ri # xato # xato
Yozish:   gap ___ # javob|boshqa to'g'ri javob
Tuzish:   so'z / so'z / so'z # to'liq gap|boshqa to'g'ri gap
"""
T = ("Tanlang", "Выберите", "Mos variantni tanlang.", "Выберите подходящий вариант.", 0)
Y = lambda uz, ru: ("Yozing", "Впишите", uz, ru, 1)
G = lambda uz="So'zlardan gap tuzing.", ru="Составьте предложение из слов.": ("Gap tuzing", "Составьте предложение", uz, ru, 2)

U = [
("to be: am, is, are", "to be: am, is, are", ["to-be"],
"""• Kim yoki nima ekanini aytish: I am, he / she / it is, you / we / they are. O'zbekchada bu fe'l tushib qoladi, inglizchada esa doim kerak.
  I am a student. — Men talabaman.
  Our town is small. — Shahrimiz kichkina.
• Inkor va so'roq: inkorda not qo'shiladi, so'roqda fe'l oldinga chiqadi.
  They aren't at home. — Ular uyda emas.
  Is Malika your sister? — Malika singlingizmi?""",
"""• Кто или что: I am, he / she / it is, you / we / they are. По-русски этот глагол опускается, по-английски он нужен всегда.
  I am a student. — Я студент.
  Our town is small. — Наш город маленький.
• Отрицание и вопрос: в отрицании добавляется not, в вопросе глагол выходит вперёд.
  They aren't at home. — Их нет дома.
  Is Malika your sister? — Малика твоя сестра?""",
[(T, """Dilnoza ___ from Andijan. # is # are # am
I ___ late today, sorry. # am # is # are
My brothers ___ very tall. # are # is # am
___ this seat free? # Is # Are # Am
The apples ___ on the table. # are # is # am
You and Jasur ___ in my group. # are # is # am
It ___ cold outside, take a coat. # is # are # am
We ___ hungry. We have just had lunch. # aren't # isn't # are"""),
(Y("am, is, are, isn't yoki aren't yozing.", "Впишите am, is, are, isn't или aren't."), """My name ___ Bekzod. # is
My parents ___ doctors. They work in a hospital. # are
Tashkent ___ a village. It is a big city. # isn't|is not
I ___ twenty years old. # am
Where ___ my keys? # are
Lemons ___ sweet. They are sour. # aren't|are not
How old ___ your grandfather? # is
The shops ___ open now. Let's go tomorrow. # aren't|are not"""),
(G(), """is / a / Kamola / nurse # Kamola is a nurse
not / we / are / tired # We are not tired
your / where / is / teacher / ? # Where is your teacher
from / are / they / Samarkand / ? # Are they from Samarkand
very / this / is / soup / hot # This soup is very hot
I / not / am / a / driver # I am not a driver""")]),

("a / an, ko'plik, this / these", "a / an, множественное число, this / these", ["articles", "countable"],
"""• a yoki an: undosh tovushdan oldin a, unli tovushdan oldin an. Harfga emas, tovushga qaraladi.
  She has an umbrella. — Uning soyaboni bor.
  He is at a university. — U universitetda.
• Ko'plik: ko'p so'zlarga -s qo'shiladi, s, x, ch, sh dan keyin -es keladi. Ayrim so'zlar o'zgaradi.
  one child, two children — bitta bola, ikkita bola
  one box, three boxes — bitta quti, uchta quti
• Ko'rsatish: yaqindagi bitta narsa this, bir nechtasi these; uzoqdagi bitta narsa that, bir nechtasi those.
  These shoes are new. — Bu tufli yangi.""",
"""• a или an: перед согласным звуком a, перед гласным an. Важен звук, а не буква.
  She has an umbrella. — У неё есть зонт.
  He is at a university. — Он в университете.
• Множественное число: обычно добавляется -s, после s, x, ch, sh добавляется -es. Некоторые слова меняются.
  one child, two children — один ребёнок, двое детей
  one box, three boxes — одна коробка, три коробки
• Указание: рядом один предмет this, несколько these; далеко один предмет that, несколько those.
  These shoes are new. — Эти туфли новые.""",
[(T, """There is ___ orange in my bag. # an # a # two
He works as ___ engineer. # an # a # the two
It takes ___ hour by bus. # an # a # some
She wears ___ uniform at work. # a # an # these
Look at ___ stars up there! # those # this # that
___ biscuit in my hand is for you. # This # These # Those
Two ___ are waiting at the stop. # women # woman # womans
___ are my new glasses. # These # This # That"""),
(Y("Qavsdagi so'zning ko'plik shaklini yozing.", "Впишите множественное число слова в скобках."), """We need three ___ for the picnic. (knife) # knives
There are five ___ in the family. (child) # children
Brush your ___ before bed. (tooth) # teeth
I have two English ___ today. (class) # classes
These ___ are too heavy. (box) # boxes
Many ___ visit Samarkand. (tourist) # tourists
My uncle has ten ___. (sheep) # sheep
Two ___ were born in our street. (baby) # babies"""),
(G(), """an / is / this / old / map # This is an old map
are / those / whose / books / ? # Whose books are those|Whose are those books
these / fresh / are / tomatoes # These tomatoes are fresh
has / an / she / egg / for breakfast # She has an egg for breakfast
is / that / a / bridge / long # That is a long bridge|That's a long bridge
men / two / are / there / outside # There are two men outside""")]),

("Egalik: my, your, 's", "Принадлежность: my, your, 's", ["have-got"],
"""• Egalik so'zlari: my, your, his, her, its, our, their. Ular otdan oldin keladi va ko'plikda o'zgarmaydi.
  Their house is near the river. — Ularning uyi daryo yonida.
• Ism bilan: odam ismiga 's qo'shiladi. Ko'plikdagi -s dan keyin faqat apostrof qo'yiladi.
  This is Otabek's bike. — Bu Otabekning velosipedi.
  My parents' car is white. — Ota-onamning mashinasi oq.
• Otsiz ishlatish: mine, yours, his, hers, ours, theirs.
  That pen is mine. — Bu ruchka meniki.""",
"""• Притяжательные слова: my, your, his, her, its, our, their. Они стоят перед существительным и не меняются.
  Their house is near the river. — Их дом у реки.
• С именем: к имени добавляется 's. После -s множественного числа ставится только апостроф.
  This is Otabek's bike. — Это велосипед Отабека.
  My parents' car is white. — Машина моих родителей белая.
• Без существительного: mine, yours, his, hers, ours, theirs.
  That pen is mine. — Эта ручка моя.""",
[(T, """Nodira is looking for ___ phone. She left it here. # her # she # hers
We love ___ new flat. # our # ours # us
Is this umbrella ___? # yours # your # you
The dog is eating ___ food. # its # it's # it
These are not my gloves. They are ___. # his # him # he
___ laptop is on the desk? # Whose # Who's # Who
My ___ name is Rustam. # father's # father # fathers
Sardor and Aziza are here with ___ son. # their # there # theirs"""),
(Y("Qavsdagi so'zdan kerakli shaklni yozing.", "Впишите нужную форму слова в скобках."), """This is ___ classroom. (we) # our
___ birthday is in May. (I) # My
Where is ___ jacket? (Jasur) # Jasur's
The red car is ___. (they) # theirs
Shahnoza is helping ___ mother. (she) # her
My two ___ room is upstairs. (sisters) # sisters'
Is this seat ___? (you) # yours
He always forgets ___ keys. (he) # his"""),
(G(), """is / teacher's / this / the / chair # This is the teacher's chair
phone / your / is / where / ? # Where is your phone
mine / not / is / bag / that # That bag is not mine|That bag isn't mine
is / her / a / brother / student # Her brother is a student
our / are / kind / neighbours # Our neighbours are kind
whose / is / idea / this / ? # Whose idea is this|Whose is this idea""")]),

("have got", "have got", ["have-got"],
"""• Bor yoki yo'q: I / you / we / they have got, he / she / it has got.
  Farrux has got a new camera. — Farruxning yangi kamerasi bor.
  We've got two cats. — Bizning ikkita mushugimiz bor.
• Inkor va so'roq: haven't got, hasn't got. So'roqda have yoki has oldinga chiqadi.
  I haven't got a pen. — Menda ruchka yo'q.
  Has she got long hair? — Uning sochi uzunmi?""",
"""• Есть или нет: I / you / we / they have got, he / she / it has got.
  Farrux has got a new camera. — У Фарруха новая камера.
  We've got two cats. — У нас две кошки.
• Отрицание и вопрос: haven't got, hasn't got. В вопросе have или has выходит вперёд.
  I haven't got a pen. — У меня нет ручки.
  Has she got long hair? — У неё длинные волосы?""",
[(T, """My aunt ___ a small bakery. # has got # have got # is got
___ you got a minute? # Have # Has # Are
We ___ any milk. Let's buy some. # haven't got # hasn't got # have got
The house ___ a garden, only a yard. # hasn't got # haven't got # isn't got
I ___ a headache. # have got # has got # am got
Has your phone ___ a good battery? # got # get # have
"Have they got a car?" "No, they ___." # haven't # hasn't # aren't
Birds ___ two wings. # have got # has got # are"""),
(Y("have, has, haven't yoki hasn't yozing.", "Впишите have, has, haven't или hasn't."), """Lola ___ got green eyes. # has
My grandparents ___ got an old radio, and it still works. # have
I can't call him. I ___ got his number. # haven't|have not
___ your sister got a bike? # Has
Our school is small. It ___ got a swimming pool. # hasn't|has not
"Has Timur got a dog?" "Yes, he ___." # has
How many cousins ___ you got? # have
They are cold because they ___ got their coats. # haven't|have not"""),
(G(), """got / has / he / a / beard # He has got a beard|He's got a beard
you / have / a / got / pencil / ? # Have you got a pencil
haven't / we / got / time # We haven't got time
she / got / what / has / in her bag / ? # What has she got in her bag
a / got / room / my / has / big window # My room has got a big window
got / hasn't / a / the / hotel / lift # The hotel hasn't got a lift""")]),

("there is / there are, joy predloglari", "there is / there are, предлоги места", ["there-is", "prep-place"],
"""• Biror joyda nima bor: bitta narsa uchun there is, bir nechta narsa uchun there are.
  There is a market near my house. — Uyim yonida bozor bor.
  There are two chairs in the kitchen. — Oshxonada ikkita stul bor.
• Inkor va so'roq: there isn't, there aren't. So'roqda Is there yoki Are there bilan boshlanadi.
  Is there a bank here? — Bu yerda bank bormi?
• Joy predloglari
Predlog | Ma'nosi
in | ichida
on | ustida
under | tagida
next to | yonida
between | ikkitasining orasida
behind | orqasida
in front of | oldida
  The cat is under the bed. — Mushuk karavot tagida.""",
"""• Что где находится: для одного предмета there is, для нескольких there are.
  There is a market near my house. — Рядом с моим домом есть рынок.
  There are two chairs in the kitchen. — На кухне два стула.
• Отрицание и вопрос: there isn't, there aren't. Вопрос начинается с Is there или Are there.
  Is there a bank here? — Здесь есть банк?
• Предлоги места
Предлог | Значение
in | внутри
on | на
under | под
next to | рядом с
between | между
behind | позади
in front of | перед
  The cat is under the bed. — Кошка под кроватью.""",
[(T, """There ___ a pharmacy on this street. # is # are # have
There ___ thirty students in the hall. # are # is # has
___ there any eggs in the fridge? # Are # Is # Have
There ___ a lift, so we have to walk up. # isn't # aren't # is
The picture is ___ the wall. # on # in # between
Tuesday comes ___ Monday and Wednesday. # between # behind # under
The milk is ___ the fridge. # in # on # at
The bus stops right ___ our school. We just cross the pavement. # in front of # between # under"""),
(Y("there is, there are, is there yoki are there yozing.", "Впишите there is, there are, is there или are there."), """___ a big tree in our yard. # There is|There's
___ seven days in a week. # There are
___ a post office near here? # Is there
How many rooms ___ in the hotel? # are there
Be careful, ___ some glass on the floor. # there is|there's
___ any buses after midnight? # Are there
Look! ___ two birds on the roof. # There are
___ a message for me? # Is there"""),
(G(), """a / there / under / ball / is / the table # There is a ball under the table|There's a ball under the table
there / any / aren't / shops / here # There aren't any shops here
a / is / there / near here / cinema / ? # Is there a cinema near here
next to / is / the bank / the park # The bank is next to the park|The park is next to the bank
the door / the / behind / is / broom # The broom is behind the door
are / people / there / many / in the square # There are many people in the square""")]),

("Present Simple", "Present Simple", ["pres-simple"],
"""• Odat va doimiy holat: I / you / we / they bilan fe'l o'zgarmaydi, he / she / it bilan -s yoki -es qo'shiladi.
  My father drives a bus. — Otam avtobus haydaydi.
  We live in Asaka. — Biz Asakada yashaymiz.
• Inkor (don't / doesn't + V1): doesn't dan keyin fe'lga -s qo'shilmaydi.
  She doesn't eat meat. — U go'sht yemaydi.
• So'roq (Do / Does + ega + V1): javob ham do yoki does bilan beriladi.
  Does Aziz speak Russian? — Aziz ruscha gapiradimi?""",
"""• Привычки и постоянные факты: с I / you / we / they глагол не меняется, с he / she / it добавляется -s или -es.
  My father drives a bus. — Мой отец водит автобус.
  We live in Asaka. — Мы живём в Асаке.
• Отрицание (don't / doesn't + V1): после doesn't окончание -s не нужно.
  She doesn't eat meat. — Она не ест мясо.
• Вопрос (Do / Does + подлежащее + V1): отвечают тоже с do или does.
  Does Aziz speak Russian? — Азиз говорит по-русски?""",
[(T, """My mother ___ bread every morning. # bakes # bake # baking
Cats ___ swimming. # don't like # doesn't like # not like
___ your brother play chess? # Does # Do # Is
Water ___ at 100 degrees. # boils # boil # is boil
Umid ___ to work by bus. # goes # go # gos
What time ___ the lesson start? # does # do # is
We ___ on Sundays. It's our day off. # don't work # doesn't work # work not
"Do you drink coffee?" "Yes, I ___." # do # am # drink"""),
(Y("Qavsdagi fe'lni Present Simple shaklida yozing.", "Поставьте глагол в скобках в Present Simple."), """Zarina ___ TV in the evening. (watch) # watches
They ___ in a small village. (live) # live
My uncle ___ English at school. (teach) # teaches
The baby ___ a lot. (cry) # cries
I ___ meat. I'm a vegetarian. (not eat) # don't eat|do not eat
The museum ___ on Mondays. It is closed. (not open) # doesn't open|does not open
Our neighbour ___ two horses. (have) # has
We ___ our grandmother every week. (visit) # visit"""),
(G(), """does / she / where / work / ? # Where does she work
don't / they / meat / buy # They don't buy meat
tea / you / like / do / green / ? # Do you like green tea
the / leaves / at six / train # The train leaves at six
doesn't / brother / my / smoke # My brother doesn't smoke
do / what / do / you / on Sundays / ? # What do you do on Sundays""")]),

("always, often, never va at / on / in", "always, often, never и at / on / in", ["adverbs", "prep-time"],
"""• Qanchalik tez-tez: always, usually, often, sometimes, rarely, never. Ular asosiy fe'ldan oldin, to be dan keyin keladi.
  I often walk to work. — Men ko'pincha ishga piyoda boraman.
  He is never late. — U hech qachon kechikmaydi.
• Vaqt: soat bilan at, kun va sana bilan on, oy, yil va fasl bilan in.
  The shop opens at nine. — Do'kon to'qqizda ochiladi.
  We met on Friday. — Biz juma kuni uchrashdik.
  It snows in winter. — Qishda qor yog'adi.""",
"""• Как часто: always, usually, often, sometimes, rarely, never. Они стоят перед основным глаголом, но после to be.
  I often walk to work. — Я часто хожу на работу пешком.
  He is never late. — Он никогда не опаздывает.
• Время: с часами at, с днями и датами on, с месяцами, годами и временами года in.
  The shop opens at nine. — Магазин открывается в девять.
  We met on Friday. — Мы встретились в пятницу.
  It snows in winter. — Зимой идёт снег.""",
[(T, """The film starts ___ half past seven. # at # on # in
My birthday is ___ 14 March. # on # in # at
Schools close ___ summer. # in # on # at
Vegetarians ___ eat meat. # never # always # usually
Navruz is ___ March. # in # on # at
I don't like driving ___ night. # at # on # in
See you ___ Monday morning! # on # in # at
He gets up at five every day. He ___ gets up early. # always # never # rarely"""),
(Y("at, on yoki in yozing.", "Впишите at, on или in."), """Lunch is ___ one o'clock. # at
She was born ___ 2004. # in
We have a test ___ Thursday. # on
The leaves fall ___ autumn. # in
I drink tea ___ the morning. # in
The shop is busy ___ the weekend. # at|on
New Year's Eve is ___ 31 December. # on
The bus leaves ___ 8.15. # at"""),
(G("Ravish o'z joyida tursin.", "Поставьте наречие на своё место."), """usually / I / tea / drink / after lunch # I usually drink tea after lunch|After lunch I usually drink tea|Usually I drink tea after lunch
is / always / she / polite # She is always polite|She's always polite
never / eats / he / breakfast # He never eats breakfast
are / often / the buses / full # The buses are often full
do / sometimes / they / homework / together # They sometimes do homework together|Sometimes they do homework together
rarely / we / TV / watch # We rarely watch TV""")]),

("can, can't va buyruq gap", "can, can't и повелительное наклонение", ["can-could"],
"""• can + V1: qo'lidan kelish, ruxsat va iltimos. Hamma shaxsda bir xil, -s va to qo'shilmaydi.
  Kamron can cook plov. — Kamron osh pishira oladi.
  Can I sit here? — Shu yerga o'tirsam maylimi?
• can't: qo'lidan kelmaslik yoki ruxsat yo'qligi.
  You can't park here. — Bu yerda mashina qo'yish mumkin emas.
• Buyruq: gap fe'lning o'zi bilan boshlanadi, taqiq uchun Don't qo'yiladi.
  Open the window, please. — Iltimos, derazani oching.
  Don't touch the wires. — Simlarga tegmang.""",
"""• can + V1: умение, разрешение и просьба. Форма одна для всех лиц, без -s и без to.
  Kamron can cook plov. — Камрон умеет готовить плов.
  Can I sit here? — Можно мне сесть здесь?
• can't: неумение или запрет.
  You can't park here. — Здесь нельзя парковаться.
• Просьба и приказ: предложение начинается с глагола, для запрета ставится Don't.
  Open the window, please. — Откройте окно, пожалуйста.
  Don't touch the wires. — Не трогайте провода.""",
[(T, """My little sister ___ write her name. She is only three. # can't # can # isn't
Penguins can swim, but they ___ fly. # can't # can # aren't
He can ___ three languages. # speak # speaks # to speak
___ I use your charger, please? # Can # Am # Do
___ late! The train won't wait. # Don't be # Not be # Aren't
___ your hands before dinner. # Wash # Washes # Washing
___ you hear that noise? # Can # Are # Has
Please ___ quiet in the library. # be # are # is"""),
(Y("can, can't yoki don't yozing.", "Впишите can, can't или don't."), """Speak up, please. I ___ hear you. # can't|cannot|can not
___ worry, everything is fine. # Don't
Dilshod is a good swimmer. He ___ swim two kilometres. # can
It's too dark. We ___ see the road. # can't|cannot|can not
___ you help me with this box, please? # Can
___ open that door! The dog is outside. # Don't
Fish ___ live without water. # can't|cannot|can not
You ___ pay by card or in cash. # can"""),
(G(), """play / can / she / the piano # She can play the piano
you / me / can / help / ? # Can you help me
run / don't / the / in / corridor # Don't run in the corridor
off / the / turn / light # Turn off the light|Turn the light off
can't / find / I / my / ticket # I can't find my ticket
he / how fast / can / type / ? # How fast can he type""")]),

("Present Continuous", "Present Continuous", ["pres-cont", "ps-vs-pc"],
"""• Hozir bo'layotgan ish (am / is / are + V-ing): now, at the moment, Look! kabi so'zlar bilan ko'p keladi.
  The children are sleeping. — Bolalar uxlayapti.
  I'm not listening to music. — Men musiqa tinglamayapman.
• Yozilishi: oxirgi e tushadi (make, making), qisqa bo'g'inda undosh ikkilanadi (run, running).
• Farqi: odat uchun Present Simple, ayni damdagi ish uchun Present Continuous.
  He usually wears a suit, but today he is wearing jeans. — U odatda kostyum kiyadi, bugun esa jinsi kiygan.""",
"""• Действие происходит сейчас (am / is / are + V-ing): часто со словами now, at the moment, Look!
  The children are sleeping. — Дети спят.
  I'm not listening to music. — Я не слушаю музыку.
• Написание: конечная e выпадает (make, making), в кратком слоге согласная удваивается (run, running).
• Разница: для привычки Present Simple, для действия в данный момент Present Continuous.
  He usually wears a suit, but today he is wearing jeans. — Обычно он носит костюм, но сегодня он в джинсах.""",
[(T, """Look! It ___. # is snowing # snows # snow
Be quiet, the baby ___. # is sleeping # sleeps # sleep
I ___ to the gym twice a week. # go # am going # going
What ___ you doing at the moment? # are # do # is
She usually drinks tea, but today she ___ coffee. # is drinking # drinks # drink
The sun ___ in the east. # rises # is rising # rise
They ___ TV now. They're in the garden. # aren't watching # don't watch # isn't watching
___ he working today? # Is # Does # Are"""),
(Y("Qavsdagi fe'lni Present Continuous shaklida yozing.", "Поставьте глагол в скобках в Present Continuous."), """Hurry up! Everyone ___ for us. (wait) # is waiting
My sisters ___ a cake now. (make) # are making
I ___ a letter to my aunt. (write) # am writing
Look at Bobur! He ___ so fast. (run) # is running
We ___ lunch right now. (have) # are having
The phone ___. Can you answer it? (ring) # is ringing
You can turn off the TV. I ___ it. (not watch) # am not watching
The boys ___ in the river now. (swim) # are swimming"""),
(G(), """is / dinner / cooking / Dad # Dad is cooking dinner
you / are / crying / why / ? # Why are you crying
not / it / raining / is # It is not raining|It isn't raining|It's not raining
they / playing / are / football / ? # Are they playing football
I / for / looking / am / glasses / my # I am looking for my glasses
sitting / who / is / there / ? # Who is sitting there|Who's sitting there""")]),

("some, any, much, many", "some, any, much, many", ["countable"],
"""• Sanaladigan va sanalmaydigan otlar: apple, egg, chair sanaladi; water, bread, money sanalmaydi va ko'plik olmaydi.
• some va any: darak gapda some, inkor va ko'p so'roqlarda any. Taklif qilganda ham some ishlatiladi.
  There is some rice in the bag. — Xaltada guruch bor.
  We haven't got any sugar. — Bizda shakar yo'q.
  Would you like some tea? — Choy ichasizmi?
• Miqdor: many sanaladigan, much sanalmaydigan otlar bilan. a few va a little ham shunday farqlanadi.
  How much money do you need? — Sizga qancha pul kerak?""",
"""• Исчисляемые и неисчисляемые: apple, egg, chair можно сосчитать; water, bread, money нельзя, у них нет множественного числа.
• some и any: в утверждении some, в отрицании и большинстве вопросов any. В предложении угостить тоже some.
  There is some rice in the bag. — В мешке есть рис.
  We haven't got any sugar. — У нас нет сахара.
  Would you like some tea? — Хотите чаю?
• Количество: many с исчисляемыми, much с неисчисляемыми. Так же различаются a few и a little.
  How much money do you need? — Сколько денег тебе нужно?""",
[(T, """How ___ sugar do you take? # much # many # few
How ___ people live in your village? # many # much # little
There isn't ___ juice left. # any # some # many
Would you like ___ grapes? # some # much # a little
I have ___ friends in Bukhara, maybe three. # a few # a little # much
Add ___ salt, not too much. # a little # a few # many
We don't have ___ time. Hurry! # much # many # some
There are ___ potatoes in the basket. # some # any # much"""),
(Y("some, any, much yoki many yozing.", "Впишите some, any, much или many."), """How ___ does this shirt cost? # much
There aren't ___ clouds in the sky today. # any|many
How ___ lessons do you have on Friday? # many
I bought ___ bread on the way home. # some
Is there ___ news from Laylo? # any
How ___ water do plants need? # much
There are ___ letters for you on the desk. # some|many
She is new here and doesn't have ___ friends yet. # many|any"""),
(G(), """much / how / is / melon / this / ? # How much is this melon
any / we / got / haven't / butter # We haven't got any butter
some / there / on / is / the shelf / honey # There is some honey on the shelf|There's some honey on the shelf
many / how / you / do / books / have / ? # How many books do you have
like / would / you / soup / some / ? # Would you like some soup
a / there / are / eggs / few / left # There are a few eggs left""")]),

("So'roq so'zlari", "Вопросительные слова", ["questions"],
"""• Asosiy so'roq so'zlar
So'z | Ma'nosi
who | kim
what | nima
where | qayerda
when | qachon
why | nega
how | qanday
which | qaysi
whose | kimning
• Tartib: so'roq so'z, yordamchi fe'l, ega, asosiy fe'l.
  Where do your cousins live? — Amakivachchalaringiz qayerda yashaydi?
  When is the exam? — Imtihon qachon?
• how bilan birikmalar
Birikma | Ma'nosi
how old | necha yosh
how far | qancha uzoq
how long | qancha vaqt
how often | qanchalik tez-tez
  How far is the station? — Vokzal qancha uzoqda?""",
"""• Основные вопросительные слова
Слово | Значение
who | кто
what | что
where | где
when | когда
why | почему
how | как
which | который
whose | чей
• Порядок: вопросительное слово, вспомогательный глагол, подлежащее, основной глагол.
  Where do your cousins live? — Где живут твои двоюродные братья?
  When is the exam? — Когда экзамен?
• Сочетания с how
Сочетание | Значение
how old | сколько лет
how far | как далеко
how long | как долго
how often | как часто
  How far is the station? — Как далеко вокзал?""",
[(T, """"___ is your teacher?" "Mr Karimov." # Who # What # Where
"___ do you live?" "In Fergana." # Where # When # Who
"___ is she crying?" "Because she lost her cat." # Why # When # Which
"___ does the match start?" "At eight." # When # Where # Who
"___ is your son?" "He's six." # How old # How long # How far
"___ do you go to the dentist?" "Twice a year." # How often # How far # How old
"___ bag is yours?" "The blue one." # Which # Who # When
"___ is it to the airport?" "About ten kilometres." # How far # How often # How old"""),
(Y("So'roq so'zini yozing.", "Впишите вопросительное слово."), """"___ is in the box?" "A pair of shoes." # What
"___ is your birthday?" "In June." # When
"___ are my socks?" "Under the chair." # Where
"___ are you late?" "Because the bus broke down." # Why
"___ do you go to school?" "By bike." # How
"___ is that man?" "He's my uncle." # Who
"___ coat is this?" "It's Malika's." # Whose
"How ___ does the film last?" "Two hours." # long"""),
(G("So'roq gap tuzing.", "Составьте вопрос."), """do / what / want / you / ? # What do you want
the / is / where / bus stop / ? # Where is the bus stop
she / does / why / work / at night / ? # Why does she work at night
often / you / how / cook / do / ? # How often do you cook
is / favourite / colour / what / your / ? # What is your favourite colour|What's your favourite colour
open / when / the bank / does / ? # When does the bank open""")]),

("was, were va Past Simple", "was, were и Past Simple", ["past-simple"],
"""• to be o'tgan zamonda: I / he / she / it was, you / we / they were.
  The weather was lovely yesterday. — Kecha ob-havo ajoyib edi.
• Tugagan ish (V2): to'g'ri fe'llarga -ed qo'shiladi, noto'g'ri fe'llar yodlanadi.
  We visited Khiva last year. — O'tgan yili Xivaga bordik.
  She bought a new dress. — U yangi ko'ylak sotib oldi.
• Inkor va so'roq (didn't + V1): did o'tgan zamonni o'zi ko'rsatadi, fe'l esa birinchi shaklga qaytadi.
  Did you see the film? — Filmni ko'rdingizmi?
• Vaqt so'zlari: yesterday, last week, two days ago, in 2020.""",
"""• to be в прошедшем: форма was для I / he / she / it, форма were для you / we / they.
  The weather was lovely yesterday. — Вчера была прекрасная погода.
• Завершённое действие (V2): к правильным глаголам добавляется -ed, неправильные нужно запомнить.
  We visited Khiva last year. — В прошлом году мы ездили в Хиву.
  She bought a new dress. — Она купила новое платье.
• Отрицание и вопрос (didn't + V1): did уже показывает прошедшее время, глагол возвращается в первую форму.
  Did you see the film? — Ты видел этот фильм?
• Слова времени: yesterday, last week, two days ago, in 2020.""",
[(T, """We ___ at home last night. # were # was # are
Did you ___ your homework? # do # did # done
She ___ to Tashkent two days ago. # went # goes # go
I ___ the answer, so I asked the teacher. # didn't know # don't knew # didn't knew
The soup ___ delicious. I ate two bowls. # was # were # is being
Anvar ___ his leg last winter. # broke # break # breaks
___ it cold yesterday? # Was # Were # Did
They ___ the old bridge in 1965. # built # build # builded"""),
(Y("Qavsdagi fe'lni o'tgan zamonda yozing.", "Поставьте глагол в скобках в прошедшее время."), """I ___ my old teacher in the park yesterday. (meet) # met
The concert ___ at seven and ended at nine. (start) # started
We ___ a taxi because it was late. (take) # took
He ___ a letter to the newspaper last week. (write) # wrote
It was hot, so we ___ in the lake. (swim) # swam
Mum ___ manti for dinner last night. (make) # made
The bus ___ at our stop this morning. We waited in vain. (not stop) # didn't stop|did not stop
My keys ___ in my pocket all the time. (be) # were"""),
(G(), """was / where / yesterday / he / ? # Where was he yesterday
didn't / I / the / hear / phone # I didn't hear the phone
you / did / well / sleep / ? # Did you sleep well
last / moved / we / year # We moved last year|Last year we moved
the shops / open / weren't # The shops weren't open
she / did / what / say / ? # What did she say""")]),

("Sifat darajalari", "Степени сравнения", ["comparison"],
"""• Ikki narsani solishtirish: qisqa sifatga -er, uzun sifatdan oldin more qo'shiladi, keyin than keladi.
  Andijan is smaller than Tashkent. — Andijon Toshkentdan kichikroq.
  This phone is more expensive than mine. — Bu telefon menikidan qimmatroq.
• Eng ustuni: qisqa sifat the oldest kabi, uzun sifat the most famous kabi yasaladi.
  It is the oldest tree in the village. — Bu qishloqdagi eng qari daraxt.
• Alohida shakllar
Oddiy | Qiyosiy | Eng ustun
good | better | the best
bad | worse | the worst
far | further | the furthest
• Tenglik (as + sifat + as): ikki narsa bir xil bo'lganda ishlatiladi.
  He is as tall as his father. — Uning bo'yi otasiniki bilan teng.""",
"""• Сравнение двух предметов: к короткому прилагательному -er, перед длинным more, затем than.
  Andijan is smaller than Tashkent. — Андижан меньше Ташкента.
  This phone is more expensive than mine. — Этот телефон дороже моего.
• Превосходная степень: короткое прилагательное как the oldest, длинное как the most famous.
  It is the oldest tree in the village. — Это самое старое дерево в деревне.
• Особые формы
Обычная | Сравнительная | Превосходная
good | better | the best
bad | worse | the worst
far | further | the furthest
• Равенство (as + прилагательное + as): когда два предмета одинаковы.
  He is as tall as his father. — Он такого же роста, как отец.""",
[(T, """A plane is ___ than a train. # faster # fast # the fastest
This is ___ day of the year. # the hottest # hotter # hot
Your handwriting is ___ than mine. # better # best # gooder
Gold is ___ than silver. # more expensive # expensiver # most expensive
January is as cold ___ December here. # as # than # like
Which is ___ river in Central Asia? # the longest # longer # long
The second test was ___ than the first. # easier # easyer # more easy than
It was ___ film I have ever seen. # the worst # worse # the baddest"""),
(Y("Qavsdagi sifatni kerakli shaklda yozing.", "Поставьте прилагательное в скобках в нужную форму."), """My bag is ___ than yours. (heavy) # heavier
He is the ___ player in the team. (good) # best
Summer here is ___ than spring. (hot) # hotter
This sofa is ___ than the old one. (comfortable) # more comfortable
It's the ___ building in the city. (tall) # tallest
The traffic is ___ today than yesterday. (bad) # worse
Health is the ___ thing in life. (important) # most important
Your room is ___ than mine. (big) # bigger"""),
(G(), """is / than / Aziza / me / older # Aziza is older than me
the / is / cheapest / this / hotel # This is the cheapest hotel|This hotel is the cheapest
more / is / than / chess / football / difficult # Chess is more difficult than football|Football is more difficult than chess
as / not / is / my car / fast / as / yours # My car is not as fast as yours|My car isn't as fast as yours
who / the / is / student / youngest / ? # Who is the youngest student|Who's the youngest student
today / better / feel / I # I feel better today|Today I feel better""")]),

("be going to", "be going to", ["going-to"],
"""• Reja va niyat (am / is / are + going to + V1): oldindan qaror qilingan ish.
  I'm going to learn Arabic next year. — Kelasi yil arab tilini o'rganmoqchiman.
• Ko'rinib turgan natija: belgisi hozir bor narsa haqida ham aytiladi.
  Look at those clouds! It's going to rain. — Bulutlarni qarang! Yomg'ir yog'adi.
• Inkor va so'roq: to be o'zgaradi, going to o'z joyida qoladi.
  Are you going to sell your car? — Mashinangizni sotmoqchimisiz?
• Vaqt so'zlari: tomorrow, next week, this evening, soon.""",
"""• План и намерение (am / is / are + going to + V1): решение уже принято.
  I'm going to learn Arabic next year. — В следующем году я собираюсь учить арабский.
• Очевидный результат: признаки видны уже сейчас.
  Look at those clouds! It's going to rain. — Посмотри на тучи! Сейчас пойдёт дождь.
• Отрицание и вопрос: меняется to be, going to остаётся на месте.
  Are you going to sell your car? — Ты собираешься продать машину?
• Слова времени: tomorrow, next week, this evening, soon.""",
[(T, """We are going to ___ a tree in the garden. # plant # planting # plants
Look out! That ladder ___ fall. # is going to # going to # are going to
___ you going to call her tonight? # Are # Do # Is
I ___ going to eat that. It smells bad. # am not # don't # isn't
Sevara is going ___ a doctor. # to be # be # being
What ___ he going to do after school? # is # does # are
They ___ going to travel this year. They have no money. # aren't # isn't # don't
It's 8.55 and the lesson starts at 9.00. We ___ be late! # are going to # going to # is going to"""),
(Y("Qavsdagi fe'lni be going to bilan yozing.", "Впишите глагол в скобках с be going to."), """I ___ my room tomorrow. (paint) # am going to paint
My cousins ___ us next week. (visit) # are going to visit
He ___ a new laptop soon. (buy) # is going to buy
Look at the sky! It ___. (snow) # is going to snow
We ___ out tonight. We're tired. (not go) # are not going to go|aren't going to go
She ___ English in London. (study) # is going to study
They ___ the match. They're losing 5:0. (not win) # are not going to win|aren't going to win
I ___ him the truth. (tell) # am going to tell"""),
(G(), """going / are / to / we / move # We are going to move
is / what / to / cook / going / she / ? # What is she going to cook|What's she going to cook
not / I / to / am / wait / going # I am not going to wait
you / are / it / going / buy / to / ? # Are you going to buy it
to / going / be / it / is / hot # It is going to be hot|It's going to be hot
when / to / they / going / are / marry / ? # When are they going to marry""")]),
]
