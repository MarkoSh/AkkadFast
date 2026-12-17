"""AkkadFast content. Akkadian (Old Babylonian unless noted) in normalized transcription; syllabic spelling, cuneiform,
Russian reading with stress and audio are generated (akk.py). Source tag 'учебная' = composed for the course from
textbook grammar (Huehnergard, A Grammar of Akkadian), not quoted from a tablet."""

U, UE = 'учебная фраза', 'composed for the course'
CATS = [('greet', 'hand'), ('talk', 'messages-square'), ('market', 'scale'), ('letter', 'mail'), ('law', 'gavel'), ('lit', 'book-open'), ('gods', 'sparkles')]
# (cat, akkadian, ru, en, tip_ru, tip_en)
PH = [
    ('greet', 'šulmum', 'Привет! (букв. «благополучие»)', 'Greetings (lit. “well-being”)', 'Тот же семитский корень, что в «шалом» и «салам».', 'The same Semitic root as shalom and salaam.'),
    ('greet', 'lū šalmāta', 'Будь здоров! (мужчине)', 'Be well! (to a man)', 'lū — «да будет», šalmāta — «ты цел».', 'lū “may”, šalmāta “you are whole”.'),
    ('greet', 'lū šalmāti', 'Будь здорова! (женщине)', 'Be well! (to a woman)', 'Окончание -āti вместо -āta: обращение к женщине.', 'The ending -āti addresses a woman.'),
    ('greet', 'anāku šalmāku', 'У меня всё хорошо.', 'I am well.', 'anāku — «я», -āku — «я есть».', 'anāku “I”, -āku “I am”.'),
    ('greet', 'damiq', 'Хорошо.', 'It is good.', 'О женском роде — damqat.', 'Feminine: damqat.'),
    ('talk', 'mannum attā', 'Кто ты? (мужчине)', 'Who are you? (to a man)', 'attā — «ты» мужчине. ' + U + '.', 'attā is “you” to a man. ' + UE + '.'),
    ('talk', 'mannum attī', 'Кто ты? (женщине)', 'Who are you? (to a woman)', 'attī — «ты» женщине.', 'attī is “you” to a woman.'),
    ('talk', 'minûm šumka', 'Как тебя зовут? (мужчине)', 'What is your name? (to a man)', 'šumum — «имя», -ka — «твой». Женщине: šumki.', 'šumum “name”, -ka “your”. To a woman: šumki.'),
    ('talk', 'šumī Warad-Sîn', 'Меня зовут Варад-Син.', 'My name is Warad-Sin.', '-ī — «мой». Связки «есть» нет.', '-ī “my”. There is no verb “to be”.'),
    ('talk', 'êš tallak', 'Куда ты идёшь?', 'Where are you going?', 'êš — «куда».', 'êš “where to”.'),
    ('talk', 'ana ālim allak', 'Я иду в город.', 'I am going to the city.', 'Глагол в конце фразы. ana — «в, к».', 'The verb comes last. ana “to”.'),
    ('talk', 'akalam akkal', 'Я ем хлеб.', 'I eat bread.', '-am — винительный падеж: что ем.', '-am marks the object.'),
    ('talk', 'šikaram ašatti', 'Я пью пиво.', 'I drink beer.', '', ''),
    ('talk', 'ul īde', 'Я не знаю.', 'I do not know.', 'ul — «не».', 'ul “not”.'),
    ('talk', 'anna', 'Да.', 'Yes.', '', ''),
    ('talk', 'ulla', 'Нет.', 'No.', '', ''),
    ('talk', 'alkam', 'Иди сюда! (мужчине)', 'Come here! (to a man)', '-am — «сюда». Женщине: alkī.', '-am “hither”. To a woman: alkī.'),
    ('talk', 'tišab', 'Садись! (мужчине)', 'Sit down! (to a man)', 'Женщине: tišbī.', 'To a woman: tišbī.'),
    ('market', 'šīm annîm kī maṣi', 'Сколько это стоит?', 'How much is this?', 'šīmum — «цена», kī maṣi — «сколько».', 'šīmum “price”, kī maṣi “how much”.'),
    ('market', 'kaspam ul īšu', 'У меня нет серебра.', 'I have no silver.', 'Деньгами было взвешенное серебро.', 'Money was weighed silver.'),
    ('market', 'še\'am leqe', 'Возьми ячмень.', 'Take the barley.', 'leqe — повелительное от leqûm «брать».', 'leqe: imperative of leqûm “take”.'),
    ('market', 'kaspam idnam', 'Дай мне серебро!', 'Give me the silver!', 'idin «дай» + -am «мне сюда».', 'idin “give” + -am “to me here”.'),
    ('market', 'šīmum waqar', 'Это дорого.', 'This is expensive.', 'waqrum — «дорогой»; ' + U + '.', 'waqrum “expensive”; ' + UE + '.'),
    ('letter', 'ana bēliya qibīma', 'Моему господину скажи:', 'Say to my lord:', 'Так начинались тысячи писем: обращение к тому, кто прочтёт вслух.', 'How thousands of letters began: addressed to the one who reads it aloud.'),
    ('letter', 'umma Warad-Sîn-ma', 'Так говорит Варад-Син:', 'Thus says Warad-Sin:', 'umma … -ma вводит прямую речь.', 'umma … -ma introduces speech.'),
    ('letter', 'Šamaš u Marduk liballiṭūka', 'Да хранят тебя Шамаш и Мардук!', 'May Shamash and Marduk keep you alive!', 'Стандартное приветствие старовавилонского письма.', 'The standard Old Babylonian greeting.'),
    ('letter', 'lū šalmāta lū balṭāta', 'Будь цел, будь жив!', 'May you be well, may you live!', 'Вторая часть приветствия.', 'The second half of the greeting.'),
    ('letter', 'šulumka šupram', 'Напиши мне, как ты.', 'Write me how you are.', 'šulumka — «твоё благополучие», šupram — «пришли мне».', 'šulumka “your well-being”, šupram “send me”.'),
    ('law', 'šumma awīlum', 'Если человек…', 'If a man…', 'Так начинается почти каждый из 282 законов Хаммурапи.', 'Nearly every law of Hammurabi starts like this.'),
    ('law', 'šumma awīlum īn mār awīlim uḫtappid īnšu uḫappadū', 'Если человек лишил глаза сына человека, его глаз лишат.', 'If a man blinds the eye of another man’s son, they shall blind his eye.', 'Законы Хаммурапи, § 196: «око за око».', 'Code of Hammurabi §196: an eye for an eye.'),
    ('law', 'šumma mārum abāšu imtaḫaṣ rittašu inakkisū', 'Если сын ударил отца, ему отрубят кисть руки.', 'If a son strikes his father, they shall cut off his hand.', 'Законы Хаммурапи, § 195.', 'Code of Hammurabi §195.'),
    ('law', 'šar mīšarim', 'царь справедливости', 'king of justice', 'Так Хаммурапи называет себя в эпилоге.', 'Hammurabi’s title in his epilogue.'),
    ('lit', 'inūma ilū awīlum', 'Когда боги, (подобно) людям…', 'When the gods were man…', 'Первая строка поэмы об Атрахасисе, рассказа о потопе.', 'First line of Atrahasis, the flood story.'),
    ('lit', 'enūma eliš lā nabû šamāmū', 'Когда вверху небеса ещё не были названы…', 'When on high the heavens were not yet named…', 'Начало «Энума элиш», вавилонской поэмы творения (младовавилонский язык).', 'Opening of Enūma eliš, the creation epic (Standard Babylonian).'),
    ('lit', 'ša naqba īmuru', 'Он, видевший глубину…', 'He who saw the deep…', 'Начало поздней версии эпоса о Гильгамеше.', 'Opening of the late Gilgamesh epic.'),
    ('lit', 'Gilgāmeš êš tadâl', 'Гильгамеш, куда ты бредёшь?', 'Gilgamesh, where are you roaming?', 'Слова хозяйки таверны Сидури (старовавилонская табличка).', 'The alewife Siduri (Old Babylonian tablet).'),
    ('lit', 'balāṭam ša tasaḫḫuru lā tutta', 'Жизни, которую ищешь, ты не найдёшь.', 'The life you seek you will not find.', 'Ответ Сидури.', 'Siduri’s answer.'),
    ('lit', 'attā Gilgāmeš lū mali karaška', 'А ты, Гильгамеш, наполняй свой живот.', 'As for you, Gilgamesh, let your belly be full.', 'Совет Сидури: радуйся тому, что есть.', 'Siduri’s advice: enjoy what you have.'),
    ('lit', 'ana kurnugê qaqqari lā târi', 'В Страну без возврата…', 'To the Land of No Return…', 'Начало «Нисхождения Иштар».', 'Opening of Ishtar’s Descent.'),
    ('gods', 'Šamaš bēl dīnim', 'Шамаш, владыка суда', 'Shamash, lord of judgement', 'Солнце видит всё, поэтому оно судья.', 'The sun sees everything, so it is the judge.'),
    ('gods', 'ilī rēmēnī', 'Мой милостивый бог!', 'My merciful god!', 'ilum — «бог», -ī «мой».', 'ilum “god”, -ī “my”.'),
    ('gods', 'ilū nāṣirūka', 'Боги — твои хранители.', 'The gods are your guardians.', 'Пожелание из писем.', 'A letter blessing.'),
]
HERO_FROM = ('greet', 'talk', 'letter', 'lit')

# letter builder: (icon, akkadian, ru, en, tip_ru, tip_en)
BILL = [
    ('user', 'ana bēliya', 'Моему господину', 'To my lord', 'ana + родительный падеж: «кому».', 'ana + genitive: “to”.'),
    ('megaphone', 'qibīma', 'скажи:', 'say:', 'Повеление гонцу или чтецу.', 'An order to the messenger or reader.'),
    ('message-square', 'umma Warad-Sîn-ma', 'так говорит Варад-Син', 'thus says Warad-Sin', 'Имя отправителя между umma и -ma.', 'The sender’s name sits between umma and -ma.'),
    ('hand-heart', 'Šamaš u Marduk liballiṭūka', 'да хранят тебя Шамаш и Мардук', 'may Shamash and Marduk keep you', 'Благословение перед делом.', 'A blessing before business.'),
    ('send', 'ṭēmka šupram', 'пришли мне весть', 'send me your report', 'ṭēmum — «весть, доклад».', 'ṭēmum “news, report”.'),
]

# 01 sounds: (sym, example, ru title, ru desc, ru word, en title, en desc, en word)
SOUNDS = [
    ('a e i u', 'ālum', 'Четыре гласные', 'a, e, i, u — чисто, как в русском «а, э, и, у». Буквы «о» нет.', 'город', 'Four vowels', 'a, e, i, u — pure, as in Spanish. There is no o.', 'city'),
    ('ā ī ū', 'nārum', 'Долгота различает слова', 'Черта сверху — гласный тянется вдвое дольше, крышка (â) — ещё дольше: это след стяжения двух гласных.', 'река', 'Length matters', 'A macron means a long vowel; a circumflex (â), from contraction, is longer still.', 'river'),
    ('š', 'šamšum', 'š — «ш»', 'Как русское «ш».', 'солнце', 'š — “sh”', 'Like English sh.', 'sun'),
    ('ḫ', 'aḫum', 'ḫ — русское «х»', 'Глухой звук в горле, как арабское خ.', 'брат', 'ḫ — “ch” in loch', 'A rasp at the back of the mouth, like Arabic خ.', 'brother'),
    ('q', 'qātum', 'q — глубокое «к»', '«К» из самой глубины горла, как арабское ق. Отличается от обычного k. Озвучка читает его как «к».', 'рука', 'q — a deep k', 'A k made far back, like Arabic ق. The audio voice reads it as k.', 'hand'),
    ('ṣ', 'ṣalmum', 'ṣ — «эмфатическое» «ц/с»', 'Напряжённый звук; многие реконструируют «ц» со смыканием гортани. Озвучка читает «с».', 'изображение; чёрный', 'ṣ — emphatic s/ts', 'A tense sound, often reconstructed as an ejective ts. The audio reads s.', 'image; black'),
    ('ṭ', 'ṭuppum', 'ṭ — «эмфатическое» «т»', 'Напряжённое «т», вероятно со смыканием гортани. Озвучка читает «т».', 'табличка', 'ṭ — emphatic t', 'A tense t, probably ejective. The audio reads t.', 'tablet'),
    ('ˈ', 'awīlum', 'Ударение', 'Правило принято у ассириологов (его восстановили, оно не записано): последний долгий слог, но не самый конец слова; в словах с â, ê на конце — на нём.', 'человек', 'Stress', 'The scholarly convention (reconstructed, never written): the last heavy syllable before the end; a final â or ê takes it.', 'man'),
]
# 02 reading conventions: (mark, example, ru title, ru desc, en title, en desc)
CONV = [
    ('ā', 'awīlum', 'Нормализация', 'Так слово звучало: awīlum. Долгие гласные помечены чертой. Это то, что вы говорите.', 'Normalization', 'How the word sounded: awīlum, long vowels marked. This is what you say.'),
    ('a-wi', 'a-wi-lum', 'Транслитерация', 'Так слово записано на табличке: знак за знаком, через дефис.', 'Transliteration', 'How it is written on the tablet, sign by sign, joined by hyphens.'),
    ('-um', 'šarrum', 'Мимация', 'Старый язык добавляет -m на конце существительных: šarrum «царь». Позже она отпала.', 'Mimation', 'Old Akkadian adds -m to nouns: šarrum “king”. Later it dropped.'),
    ('LUGAL', 'šarrum', 'Шумерограмма', 'Писец часто ставил один шумерский знак вместо слова: пишут LUGAL, читают šarrum. Заглавные — имя знака.', 'Sumerogram', 'Scribes often wrote one Sumerian sign for a word: written LUGAL, read šarrum.'),
    ('{d}', 'Šamaš', 'Определитель — не читается', 'Знак-подсказка: {d} — бог, {ki} — место, {giš} — дерево. Пишется, но не произносится.', 'Determinative — silent', 'A classifier: {d} god, {ki} place, {giš} wood. Written, never spoken.'),
    ('[ ]', 'šumma', 'Скобки — табличка разбита', 'В изданиях [šum]ma значит, что первые знаки восстановлены по смыслу.', 'Brackets — broken tablet', '[šum]ma in editions means the first signs are restored.'),
]
FAMOUS = ('šumma awīlum īn mār awīlim uḫtappid īnšu uḫappadū', '«Если человек лишил глаза сына человека — его глаз лишат». Законы Хаммурапи, § 196.', '“If a man blinds the eye of a man’s son, they shall blind his eye.” Code of Hammurabi §196.')
# homophones: (sign value, akkadian, ru, en)
HOMO = [('a', 'mû', 'вода', 'water'), ('a₂', 'idum', 'рука, сторона', 'arm, side'), ('u', 'ešer', 'десять', 'ten'), ('u₂', 'šammum', 'растение', 'plant'),
        ('u₃', 'u', 'и', 'and'), ('u₄', 'ūmum', 'день', 'day'), ('i₃', 'šamnum', 'масло', 'oil'), ('e₂', 'bītum', 'дом', 'house')]

SYL_ROWS = ['', 'b', 'd', 'g', 'ḫ', 'k', 'l', 'm', 'n', 'p', 'r', 's', 'š', 't', 'z']
# grid tiles: (sign value, class v/c/l, akkadian reading, ru, en, other sign values)
GRID = [(v, 'v', v, '', '', '') for v in 'a e i u'.split()] + [
    (c + v, 'c', c + v, '', '', '') for c in 'b d g ḫ k l m n r s š t z'.split() for v in 'a i u'.split()] + [
    ('lugal', 'l', 'šarrum', 'царь', 'king', ''), ('e₂', 'l', 'bītum', 'дом, храм', 'house, temple', ''), ('an', 'l', 'ilum', 'бог; небо', 'god; sky', 'diĝir'),
    ('kur', 'l', 'mātum', 'страна; гора', 'land; mountain', ''), ('uru', 'l', 'ālum', 'город', 'city', ''), ('dumu', 'l', 'mārum', 'сын', 'son', ''),
    ('lu₂', 'l', 'awīlum', 'человек', 'man', ''), ('munus', 'l', 'sinništum', 'женщина', 'woman', ''), ('ninda', 'l', 'akalum', 'хлеб', 'bread', ''),
    ('gud', 'l', 'alpum', 'бык', 'ox', ''), ('še', 'l', 'še\'um', 'ячмень', 'barley', ''), ('dub', 'l', 'ṭuppum', 'табличка', 'tablet', ''),
    ('eme', 'l', 'lišānum', 'язык', 'tongue', ''), ('saĝ', 'l', 'qaqqadum', 'голова', 'head', ''), ('igi', 'l', 'īnum', 'глаз', 'eye', ''),
    ('šu', 'l', 'qātum', 'рука', 'hand', ''), ('a', 'l', 'mû', 'вода', 'water', ''), ('ud', 'l', 'ūmum', 'день, солнце', 'day, sun', ''),
]
# one sign, many readings: (sign, [(reading, ru, en)])
POLY = [('an', [('an', 'слог an', 'syllable an'), ('ilum', 'бог', 'god'), ('šamû', 'небо', 'sky'), ('Anum', 'бог Ану', 'the god Anu')]),
        ('ud', [('ud', 'слог ud', 'syllable ud'), ('ūmum', 'день', 'day'), ('Šamaš', 'солнце, Шамаш', 'sun, Shamash'), ('peṣûm', 'белый', 'white')]),
        ('ka', [('ka', 'слог ka', 'syllable ka'), ('pûm', 'рот', 'mouth'), ('awātum', 'слово', 'word'), ('šinnum', 'зуб', 'tooth')]),
        ('kur', [('kur', 'слог kur', 'syllable kur'), ('mātum', 'страна', 'land'), ('šadûm', 'гора', 'mountain'), ('kašādum', 'достигать', 'to reach')]),
        ('du', [('du', 'слог du', 'syllable du'), ('alākum', 'идти', 'to go'), ('izuzzum', 'стоять', 'to stand'), ('kânum', 'быть прочным', 'to be firm')])]

NUM_NAMES = {1: 'ištēn', 2: 'šina', 3: 'šalāš', 4: 'erbe', 5: 'ḫamiš', 6: 'šediš', 7: 'sebe', 8: 'samāne', 9: 'tiše', 10: 'ešer', 20: 'ešrā', 30: 'šalāšā', 40: 'erbeā', 50: 'ḫamšā', 60: 'šūši'}
# (word, "my" form, ru, en)
BODY = [('qaqqadum', 'qaqqadī', 'голова', 'head'), ('īnum', 'īnī', 'глаз', 'eye'), ('uznum', 'uznī', 'ухо; разум', 'ear; mind'), ('appum', 'appī', 'нос', 'nose'), ('pûm', 'pīya', 'рот', 'mouth'),
        ('šinnum', 'šinnī', 'зуб', 'tooth'), ('lišānum', 'lišānī', 'язык', 'tongue'), ('kišādum', 'kišādī', 'шея', 'neck'), ('qātum', 'qātī', 'рука, кисть', 'hand'), ('aḫum', 'aḫī', 'рука (вся); брат', 'arm; brother'),
        ('šēpum', 'šēpī', 'нога', 'foot'), ('libbum', 'libbī', 'сердце, нутро', 'heart'), ('irtum', 'irtī', 'грудь', 'chest'), ('zumrum', 'zumrī', 'тело', 'body'), ('birkum', 'birkī', 'колено', 'knee')]
# (infinitive, ru, en, past, present, precative, imperative, ru past, ru present, ru may, ru imperative, en past, en base)
VERB = [
    ('šaṭārum', 'писать', 'write', 'išṭur', 'išaṭṭar', 'lišṭur', 'šuṭur', 'написал', 'пишет', 'пусть напишет', 'напиши', 'wrote', 'write'),
    ('akālum', 'есть', 'eat', 'īkul', 'ikkal', 'līkul', 'akul', 'съел', 'ест', 'пусть съест', 'ешь', 'ate', 'eat'),
    ('šatûm', 'пить', 'drink', 'išti', 'išatti', 'lišti', 'šiti', 'выпил', 'пьёт', 'пусть выпьет', 'пей', 'drank', 'drink'),
    ('alākum', 'идти', 'go', 'illik', 'illak', 'lillik', 'alik', 'пошёл', 'идёт', 'пусть идёт', 'иди', 'went', 'go'),
    ('qabûm', 'говорить', 'say', 'iqbi', 'iqabbi', 'liqbi', 'qibi', 'сказал', 'говорит', 'пусть скажет', 'скажи', 'said', 'say'),
    ('šemûm', 'слышать', 'hear', 'išme', 'išemme', 'lišme', 'šime', 'услышал', 'слышит', 'пусть услышит', 'слушай', 'heard', 'hear'),
    ('nadānum', 'давать', 'give', 'iddin', 'inaddin', 'liddin', 'idin', 'дал', 'даёт', 'пусть даст', 'дай', 'gave', 'give'),
    ('leqûm', 'брать', 'take', 'ilqe', 'ileqqe', 'lilqe', 'leqe', 'взял', 'берёт', 'пусть возьмёт', 'возьми', 'took', 'take'),
    ('epēšum', 'делать', 'do', 'īpuš', 'ippuš', 'līpuš', 'epuš', 'сделал', 'делает', 'пусть сделает', 'сделай', 'did', 'do'),
    ('amārum', 'видеть', 'see', 'īmur', 'immar', 'līmur', 'amur', 'увидел', 'видит', 'пусть увидит', 'смотри', 'saw', 'see'),
]
# (key, shown prefix, ru label, en label, ru note, en note)
MODALS = [('none', '', 'Он сделал', 'He did', 'Прошедшее (претерит), форма iprus: išṭur «он написал».', 'Past (preterite), the iprus form: išṭur “he wrote”.'),
          ('pres', '', 'Он делает', 'He does', 'Настоящее и будущее, форма iparras: средний согласный удваивается.', 'Present-future, the iparras form: the middle consonant doubles.'),
          ('not', 'ul ', 'Он не сделал', 'He didn’t', 'ul — «не» в обычном предложении; в запретах — lā.', 'ul negates statements; lā is used in prohibitions.'),
          ('may', '', 'Пусть он', 'May he', 'li- — «пусть»: lišṭur «пусть напишет».', 'li- means “may”: lišṭur “let him write”.'),
          ('imp', '', 'Сделай!', 'Do it!', 'Повеление мужчине; женщине добавляют -ī: šuṭrī.', 'Command to a man; a woman gets -ī: šuṭrī.')]
QWORDS = [('mannum', 'кто', 'who'), ('mīnum', 'что', 'what'), ('ayyānum', 'где', 'where'), ('êš', 'куда', 'where to'), ('ammīni', 'почему', 'why'), ('kīam', 'так', 'thus'), ('kī maṣi', 'сколько', 'how much'), ('mati', 'когда', 'when')]
# cases: (label, ru name, en name, example, ru, en)
CASES = [('-um', 'именительный — кто', 'nominative — the doer', 'šarrum', 'царь', 'the king'),
         ('-am', 'винительный — кого, что', 'accusative — the object', 'bītam', 'дом (строю)', 'the house (object)'),
         ('-im', 'родительный — чей', 'genitive — of', 'bīt šarrim', 'дом царя', 'the king’s house'),
         ('ana', 'к, для (+ -im)', 'to, for (+ -im)', 'ana šarrim', 'царю', 'to the king'),
         ('ina', 'в, посредством', 'in, by', 'ina bītim', 'в доме', 'in the house'),
         ('ištu', 'из, с (откуда)', 'from', 'ištu ālim', 'из города', 'from the city'),
         ('itti', 'вместе с', 'with', 'itti šarrim', 'с царём', 'with the king'),
         ('kīma', 'как', 'like', 'kīma kalbim', 'как собака', 'like a dog')]
MEASURES = [('qûm', 'ка ≈ 1 л: зерно, пиво, масло', 'qû ≈ 1 l: grain, beer, oil'), ('kurrum', 'кур = 300 ка: зерно', 'kurru = 300 qû: grain'),
            ('manûm', 'мина ≈ 500 г', 'mina ≈ 500 g'), ('šiqlum', 'сикль (шекель) ≈ 8 г серебра', 'shekel ≈ 8 g of silver'),
            ('biltum', 'талант = 60 мин ≈ 30 кг', 'talent = 60 minas ≈ 30 kg'), ('ikûm', 'ику ≈ 0,36 га поля', 'iku ≈ 0.36 ha'),
            ('mūšarum', 'сар ≈ 36 м²', 'sar ≈ 36 m²'), ('bērum', 'беру ≈ 10 км, «двойной час» пути', 'bēru ≈ 10 km, a “double hour”')]
ORDER = [('šikarum', 'пиво', 'beer', 'qûm'), ('akalum', 'хлеб', 'bread', 'qûm'), ('šamnum', 'масло', 'oil', 'qûm'), ('suluppū', 'финики', 'dates', 'qûm'),
         ('še\'um', 'ячмень', 'barley', 'kurrum'), ('kaspum', 'серебро', 'silver', 'šiqlum'), ('šipātum', 'шерсть', 'wool', 'manûm'), ('werûm', 'медь', 'copper', 'manûm'), ('eqlum', 'поле', 'field', 'ikûm')]
ECON = [
    ('food', 'Еда и напитки', 'Food & drink', [('akalum', 'хлеб', 'bread'), ('šikarum', 'пиво', 'beer'), ('šizbum', 'молоко', 'milk'), ('šamnum', 'масло', 'oil'), ('dišpum', 'мёд, сироп', 'honey, syrup'), ('suluppū', 'финики', 'dates'), ('nūnum', 'рыба', 'fish'), ('šīrum', 'мясо', 'meat')]),
    ('animals', 'Животные', 'Animals', [('immerum', 'баран', 'sheep'), ('alpum', 'бык', 'ox'), ('imērum', 'осёл', 'donkey'), ('kalbum', 'собака', 'dog'), ('enzum', 'коза', 'goat'), ('šaḫûm', 'свинья', 'pig'), ('iṣṣūrum', 'птица', 'bird'), ('nēšum', 'лев', 'lion')]),
    ('land', 'Земля и небо', 'Land & sky', [('eqlum', 'поле', 'field'), ('nārum', 'река', 'river'), ('mû', 'вода', 'water'), ('mātum', 'страна', 'land'), ('šamû', 'небо', 'sky'), ('erṣetum', 'земля', 'earth'), ('iṣum', 'дерево', 'tree'), ('šadûm', 'гора', 'mountain')]),
    ('goods', 'Материалы', 'Materials', [('kaspum', 'серебро', 'silver'), ('ḫurāṣum', 'золото', 'gold'), ('werûm', 'медь', 'copper'), ('abnum', 'камень', 'stone'), ('uqnûm', 'лазурит', 'lapis lazuli'), ('šipātum', 'шерсть', 'wool'), ('ṣubātum', 'одежда', 'garment')]),
]

SENT_TYPES = [
    ('st', 'Он сделал', 'He did', 'Порядок: кто → что → глагол. Делающий в именительном (-um), объект в винительном (-am).', 'Order: doer → object → verb. The doer takes -um, the object -am.'),
    ('neg', 'Отрицание', 'Negative', 'ul ставится прямо перед глаголом.', 'ul goes right before the verb.'),
    ('may', 'Пусть…', 'May…', 'li- перед основой — пожелание: līpuš «пусть сделает».', 'li- makes a wish: līpuš “may he do”.'),
    ('impf', 'Делает / сделает', 'Does / will do', 'Форма iparras: одна для настоящего и будущего.', 'The iparras form covers present and future.'),
    ('pl', 'Они сделали', 'They did', 'Множественное число: -ū и у существительного, и у глагола.', 'Plural: -ū on both noun and verb.'),
    ('wh', 'Кто сделал?', 'Who did?', 'mannum «кто» встаёт на место делающего.', 'mannum “who” takes the doer’s place.'),
]
ROLE = {'S': ('кто (-um)', 'doer (-um)'), 'O': ('что (-am)', 'object (-am)'), 'NEG': ('не', 'not'), 'V': ('глагол', 'verb'), 'QW': ('вопрос', 'question')}
# base: ru, en, doer, doers, object, past, present, may, plural past, translations
SENT_BASES = [
    ('царь · дом', 'king · house', 'šarrum', 'šarrū', 'bītam', 'īpuš', 'ippuš', 'līpuš', 'īpušū', {
        'st': ('Царь построил дом', 'The king built the house'), 'neg': ('Царь не построил дом', 'The king did not build the house'), 'may': ('Пусть царь построит дом', 'May the king build the house'),
        'impf': ('Царь строит дом', 'The king builds the house'), 'pl': ('Цари построили дом', 'The kings built the house'), 'wh': ('Кто построил дом?', 'Who built the house?')}),
    ('писец · табличка', 'scribe · tablet', 'ṭupšarrum', 'ṭupšarrū', 'ṭuppam', 'išṭur', 'išaṭṭar', 'lišṭur', 'išṭurū', {
        'st': ('Писец написал табличку', 'The scribe wrote the tablet'), 'neg': ('Писец не написал табличку', 'The scribe did not write the tablet'), 'may': ('Пусть писец напишет табличку', 'May the scribe write the tablet'),
        'impf': ('Писец пишет табличку', 'The scribe writes the tablet'), 'pl': ('Писцы написали табличку', 'The scribes wrote the tablet'), 'wh': ('Кто написал табличку?', 'Who wrote the tablet?')}),
    ('сын · хлеб', 'son · bread', 'mārum', 'mārū', 'akalam', 'īkul', 'ikkal', 'līkul', 'īkulū', {
        'st': ('Сын съел хлеб', 'The son ate the bread'), 'neg': ('Сын не съел хлеб', 'The son did not eat the bread'), 'may': ('Пусть сын съест хлеб', 'May the son eat the bread'),
        'impf': ('Сын ест хлеб', 'The son eats the bread'), 'pl': ('Сыновья съели хлеб', 'The sons ate the bread'), 'wh': ('Кто съел хлеб?', 'Who ate the bread?')}),
]
SENT_RULES = [
    ('arrow-right', ('Глагол — в конце', 'The verb comes last'), ('šarrum bītam īpuš — «царь дом построил».', 'šarrum bītam īpuš — “king house built”.')),
    ('target', ('Три падежа', 'Three cases'), ('-um кто, -am кого/что, -im чей (и после всех предлогов).', '-um subject, -am object, -im genitive and after every preposition.')),
    ('git-fork', ('Корень из трёх согласных', 'A root of three consonants'), ('P-R-S «решать»: iprus решил, iparras решает, parāsum решать. Как в арабском и иврите.', 'P-R-S “decide”: iprus, iparras, parāsum. As in Arabic and Hebrew.')),
    ('users', ('Мужской и женский род', 'Masculine and feminine'), ('Женский обычно с -t-: šarrum — šarratum «царица». «Ты»: attā мужчине, attī женщине.', 'Feminine usually adds -t-: šarrum — šarratum “queen”. “You”: attā (m), attī (f).')),
    ('link', ('Местоимения приклеиваются', 'Pronouns are suffixes'), ('bītī мой дом, bītka твой (м), bītki твой (ж), bīssu его дом.', 'bītī my house, bītka your (m), bītki your (f), bīssu his house.')),
    ('circle-slash', ('Нет глагола «быть»', 'No verb “to be”'), ('šarrum dannum — «царь силён». anāku šarrum — «я царь».', 'anāku šarrum — “I (am) king”.')),
]

# 07 names: (cat, voice, akkadian, sumerogram spelling or '', ru, en, tip_ru, tip_en)
NAMES = [
    ('gods', 'm', 'Šamaš', '{d}utu', 'Шамаш', 'Shamash', 'Солнце и судья.', 'The sun and judge.'),
    ('gods', 'm', 'Marduk', '{d}amar-utu', 'Мардук', 'Marduk', 'Главный бог Вавилона.', 'Chief god of Babylon.'),
    ('gods', 'f', 'Ištar', '{d}inana', 'Иштар', 'Ishtar', 'Любовь и война, Венера.', 'Love and war, Venus.'),
    ('gods', 'm', 'Ea', '{d}en-ki', 'Эа', 'Ea', 'Мудрость и пресные воды.', 'Wisdom and fresh water.'),
    ('gods', 'm', 'Anum', 'an', 'Ану', 'Anu', 'Бог неба.', 'God of the sky.'),
    ('gods', 'm', 'Enlil', '{d}en-lil₂', 'Эллиль', 'Enlil', 'Владыка ветра, царь богов.', 'Lord wind, king of gods.'),
    ('gods', 'm', 'Sîn', '{d}en-zu', 'Син', 'Sin', 'Луна.', 'The moon.'),
    ('gods', 'm', 'Adad', '{d}iškur', 'Адад', 'Adad', 'Бог бури и дождя.', 'Storm and rain.'),
    ('cities', 'f', 'Bābilim', 'ka₂-diĝir-ra{ki}', 'Вавилон', 'Babylon', '«Врата бога».', '“Gate of the god”.'),
    ('cities', 'm', 'Uruk', 'unug{ki}', 'Урук', 'Uruk', 'Город Гильгамеша.', 'Gilgamesh’s city.'),
    ('cities', 'm', 'Nippur', 'nibru{ki}', 'Ниппур', 'Nippur', 'Город Эллиля и школы писцов.', 'Enlil’s city, with scribal schools.'),
    ('cities', 'f', 'Sippar', 'ud-kib-nun{ki}', 'Сиппар', 'Sippar', 'Город Шамаша.', 'City of Shamash.'),
    ('cities', 'm', 'Akkade', 'a-ga-de₃{ki}', 'Аккаде', 'Akkad', 'Город Саргона, давший имя языку.', 'Sargon’s city, which named the language.'),
    ('kings', 'm', 'Šarrukīn', '', 'Саргон', 'Sargon', '«Царь истинный», основатель Аккадской державы.', '“True king”, founder of the Akkadian empire.'),
    ('kings', 'm', 'Narām-Sîn', '', 'Нарам-Син', 'Naram-Sin', 'Внук Саргона.', 'Sargon’s grandson.'),
    ('kings', 'm', 'Ḫammurapi', '', 'Хаммурапи', 'Hammurabi', 'Царь Вавилона, автор законов.', 'King of Babylon, the lawgiver.'),
    ('kings', 'm', 'Gilgāmeš', '{d}gilgameš₂', 'Гильгамеш', 'Gilgamesh', 'Царь Урука, герой эпоса.', 'King of Uruk, hero of the epic.'),
    ('places', 'm', 'māt Akkadim', '', 'страна Аккад', 'the land of Akkad', 'Север Двуречья.', 'Northern Babylonia.'),
    ('places', 'f', 'akkadûm', '', 'аккадский язык', 'Akkadian', 'lišānum akkadītum — «аккадский язык».', 'lišānum akkadītum — “the Akkadian tongue”.'),
    ('places', 'f', 'Idiglat', '{id₂}idigna', 'Тигр', 'Tigris', '', ''),
    ('places', 'm', 'Purattum', '{id₂}buranun', 'Евфрат', 'Euphrates', '', ''),
    ('places', 'm', 'bīt ṭuppim', 'e₂-dub-ba', 'школа', 'school', '«Дом таблички».', '“Tablet house”.'),
]
NAME_CATS = [('gods', 'sparkles'), ('cities', 'castle'), ('kings', 'crown'), ('places', 'map')]

# 08 dialogues: (key, icon, ru, en, source, steps[(line, voice, ru, en, [(reply, ru, en, ok, why_ru, why_en)])])
SCENES = [
    ('meet', 'hand', 'Знакомство', 'Meeting', U, [
        ('šulmum', 'm', 'Привет!', 'Greetings!', [('šulmum', 'Привет!', 'Greetings!', 1, '', ''), ('ulla', 'Нет.', 'No.', 0, 'На приветствие отвечают приветствием.', 'Answer a greeting with a greeting.')]),
        ('mannum attā', 'f', 'Кто ты?', 'Who are you?', [('anāku Warad-Sîn', 'Я Варад-Син.', 'I am Warad-Sin.', 1, '', ''), ('ayyānum', 'Где?', 'Where?', 0, 'mannum — «кто».', 'mannum is “who”.')]),
        ('êš tallak', 'f', 'Куда идёшь?', 'Where are you going?', [('ana ālim allak', 'Я иду в город.', 'I am going to the city.', 1, '', ''), ('akalam akkal', 'Я ем хлеб.', 'I eat bread.', 0, 'Спросили «куда»: ana …', 'You were asked where: ana …')]),
        ('lū šalmāta', 'f', 'Будь здоров!', 'Be well!', [('lū šalmāti', 'Будь здорова!', 'Be well!', 1, '', ''), ('lū šalmāta', 'Будь здоров!', 'Be well! (to a man)', 0, 'Вы отвечаете женщине: -āti.', 'You answer a woman: -āti.')]),
    ]),
    ('market', 'scale', 'На рынке', 'At the market', U, [
        ('mīnam taḫaššeḫ', 'f', 'Что тебе нужно?', 'What do you need?', [('še\'am aḫaššeḫ', 'Мне нужен ячмень.', 'I need barley.', 1, '', ''), ('ul īde', 'Не знаю.', 'I don’t know.', 0, 'Назовите товар: še\'am «ячмень».', 'Name the goods: še\'am “barley”.')]),
        ('anna leqe', 'f', 'Да, бери.', 'Yes, take it.', [('šīm annîm kī maṣi', 'Сколько это стоит?', 'How much is this?', 1, '', ''), ('mannum attī', 'Кто ты?', 'Who are you?', 0, 'Сначала цена.', 'Ask the price first.')]),
        ('ištēn šiqil kaspim', 'f', 'Один сикль серебра.', 'One shekel of silver.', [('šīmum waqar', 'Это дорого.', 'That is expensive.', 1, '', ''), ('lū šalmāti', 'Будь здорова!', 'Be well!', 0, 'Уходить рано: поторгуйтесь.', 'Too early to leave: haggle.')]),
        ('mišil šiqlim idnam', 'f', 'Дай полсикля.', 'Give half a shekel.', [('damiq', 'Хорошо.', 'Good.', 1, '', ''), ('kaspam ul īšu', 'У меня нет серебра.', 'I have no silver.', 0, 'Тогда зачем торговались?', 'Then why haggle?')]),
    ]),
    ('siduri', 'wine', 'Сидури и Гильгамеш', 'Siduri and Gilgamesh', 'Old Babylonian Gilgamesh', [
        ('Gilgāmeš êš tadâl', 'f', 'Гильгамеш, куда ты бредёшь?', 'Gilgamesh, where are you roaming?', [('balāṭam asaḫḫur', 'Я ищу жизнь.', 'I seek life.', 1, '', ''), ('šikaram ašatti', 'Я пью пиво.', 'I drink beer.', 0, 'Гильгамеш ищет бессмертие.', 'Gilgamesh is after immortality.')]),
        ('balāṭam ša tasaḫḫuru lā tutta', 'f', 'Жизни, что ищешь, не найдёшь.', 'You will not find the life you seek.', [('ammīni', 'Почему?', 'Why?', 1, '', ''), ('damiq', 'Хорошо.', 'Good.', 0, 'Тут не до «хорошо».', 'Hardly good news.')]),
        ('inūma ilū ibnû awīlūtam mūtam iškunū ana awīlūtim', 'f', 'Когда боги создали людей, смерть они определили людям.', 'When the gods made mankind, they set death for mankind.', [('ul īde', 'Я не знал.', 'I did not know.', 1, '', ''), ('alkī', 'Иди сюда!', 'Come here!', 0, 'Выслушайте совет.', 'Hear the advice out.')]),
    ]),
    ('slave', 'message-circle', 'Господин и раб', 'Master and slave', 'Dialogue of Pessimism (Standard Babylonian)', [
        ('arad mitanguranni', 'm', 'Раб, слушайся меня!', 'Slave, agree with me!', [('annû bēlī annû', 'Да, господин мой, да!', 'Yes, my lord, yes!', 1, '', ''), ('ulla', 'Нет.', 'No.', 0, 'Раб в этой сатире соглашается со всем.', 'In this satire the slave agrees to everything.')]),
        ('narkabta iṣmid', 'm', 'Запряги колесницу!', 'Harness the chariot!', [('ṣimid bēlī ṣimid', 'Запрягай, господин, запрягай!', 'Harness, my lord, harness!', 1, '', ''), ('kaspam idnam', 'Дай серебра!', 'Give me silver!', 0, 'Раб поддакивает.', 'The slave just agrees.')]),
    ]),
]
ROLES = [  # (word, ru, en, example)
    ('šarrum', 'Царь.', 'King.', 'šar Bābilim'),
    ('awīlum', 'Свободный полноправный человек в законах Хаммурапи.', 'A full free citizen in Hammurabi’s laws.', 'šumma awīlum'),
    ('muškēnum', 'Человек зависимого сословия, между свободным и рабом.', 'A commoner, between free man and slave.', 'mār muškēnim'),
    ('wardum', 'Раб. Отсюда имя Warad-Sîn «раб Сина».', 'Slave; hence the name Warad-Sin, “servant of Sin”.', 'warad šarrim'),
    ('tamkārum', 'Купец и заимодавец.', 'Merchant and moneylender.', 'itti tamkārim'),
    ('ṭupšarrum', 'Писец.', 'Scribe.', 'ṭupšarrum išṭur'),
    ('sābītum', 'Хозяйка таверны — как Сидури.', 'Alewife, like Siduri.', 'ana sābītim'),
]
# “how to address”: (eg, ru, en, pairs[(to a man, to a woman, ru, en)])
GENDER = ('attā', 'В аккадском «ты» мужчине и женщине — разные слова, и формы глагола тоже. Говоря с человеком, выбирайте род собеседника.',
          'Akkadian has different “you” for a man and a woman, and different verb forms. Pick the listener’s gender.',
          [('attā', 'attī', 'ты', 'you'), ('šumka', 'šumki', 'твоё имя', 'your name'), ('alik', 'alkī', 'иди!', 'go!'), ('tallak', 'tallakī', 'ты идёшь', 'you go'), ('lū šalmāta', 'lū šalmāti', 'будь здоров(а)', 'be well')])
SCHOOL = [
    ('school', 'Писцы учились в «доме таблички» (bīt ṭuppim): знаки, списки слов, шумерские пословицы, письма-образцы.', 'Scribes learned in the “tablet house” (bīt ṭuppim): signs, word lists, Sumerian proverbs, model letters.', 'bīt ṭuppim'),
    ('users', 'Учитель — ummiānum, «знаток».', 'The teacher was the ummiānu, “master”.', 'ummiānum'),
    ('pen-line', 'Писали тростниковой палочкой по сырой глине.', 'They wrote with a reed stylus on wet clay.', 'qan ṭuppim'),
    ('languages', 'Аккадский был языком международной переписки: по-аккадски писали друг другу фараон Египта и цари Азии (амарнский архив, XIV век до н. э.).', 'Akkadian was the language of diplomacy: Egypt’s pharaoh and Asian kings wrote to each other in it (Amarna, 14th century BCE).', 'lišānum akkadītum'),
]
MYTHS = [
    ('ban', 'Аккадский не потомок шумерского. Это семитский язык, родня арабскому и ивриту; шумерский — другой, изолированный.', 'Akkadian does not descend from Sumerian. It is Semitic, related to Arabic and Hebrew.'),
    ('ban', 'Произношение восстановлено, а не записано: по родственным языкам и написаниям. Надёжно в основном, спорно в деталях (эмфатические, ударение).', 'Pronunciation is reconstructed from related languages and spellings: solid overall, debated in detail (emphatics, stress).'),
    ('ban', 'Клинопись — не алфавит: знаки читаются слогами и целыми словами.', 'Cuneiform is not an alphabet: signs are syllables and whole words.'),
    ('ban', '«Нибиру» в вавилонских текстах — астрономический термин, а не планета-пришелец.', '“Nēberu” in Babylonian texts is an astronomical term, not a rogue planet.'),
]
WISDOM = [  # (akkadian, ru, en, source)
    ('inūma ilū ibnû awīlūtam mūtam iškunū ana awīlūtim', 'Когда боги создали людей, они назначили людям смерть.', 'When the gods made mankind, they appointed death for mankind.', 'Gilgamesh OB'),
    ('urrī u mūšī ḫitaddu attā', 'Днём и ночью радуйся.', 'Be merry day and night.', 'Gilgamesh OB'),
    ('awīlūtum mala īteneppušu šāruma', 'Всё, что делают люди, — ветер.', 'All that mankind does is but wind.', 'Gilgamesh OB'),
    ('dannum enšam ana lā ḫabālim', 'Чтобы сильный не притеснял слабого.', 'That the strong may not oppress the weak.', 'Code of Hammurabi, prologue'),
]
# determinatives: (det, look, ru, en, sumerogram example, akkadian reading, example ru, en)
DETS = [
    ('d', 'blue', 'бог — перед именем', 'god — before the name', '{d}utu', 'Šamaš', 'Шамаш', 'Shamash'),
    ('ki', 'green', 'место, город — после', 'place — after', 'unug{ki}', 'Uruk', 'Урук', 'Uruk'),
    ('ĝiš', 'yellow', 'дерево, деревянное — перед', 'wood — before', '{ĝiš}ma₂', 'eleppum', 'лодка', 'boat'),
    ('id₂', 'green', 'река — перед', 'river — before', '{id₂}buranun', 'Purattum', 'Евфрат', 'Euphrates'),
    ('na₄', 'yellow', 'камень — перед', 'stone — before', '{na₄}za-gin₃', 'uqnûm', 'лазурит', 'lapis'),
    ('tug₂', 'yellow', 'ткань — перед', 'cloth — before', '{tug₂}niĝ₂-lam₂', 'lamaḫuššûm', 'праздничная одежда', 'fine garment'),
    ('mušen', 'red', 'птица — после', 'bird — after', 'uz{mušen}', 'ūsum', 'утка', 'duck'),
    ('ku₆', 'red', 'рыба — после', 'fish — after', 'suḫur{ku₆}', 'purādum', 'карп', 'carp'),
]
DET_DRILL = [('{d}utu', 'Šamaš'), ('{d}en-ki', 'Ea'), ('{d}inana', 'Ištar'), ('unug{ki}', 'Uruk'), ('nibru{ki}', 'Nippur'), ('a-ga-de₃{ki}', 'Akkade'), ('{ĝiš}ma₂', 'eleppum'),
             ('{ĝiš}tukul', 'kakkum'), ('{na₄}kišib', 'kunukkum'), ('{na₄}za-gin₃', 'uqnûm'), ('{id₂}idigna', 'Idiglat'), ('{id₂}buranun', 'Purattum'), ('uz{mušen}', 'ūsum'), ('suḫur{ku₆}', 'purādum'), ('{tug₂}niĝ₂-lam₂', 'lamaḫuššûm')]
DET_OPT = {'d': ('бог', 'god'), 'ki': ('место', 'place'), 'ĝiš': ('дерево', 'wood'), 'na₄': ('камень', 'stone'), 'id₂': ('река', 'river'), 'mušen': ('птица', 'bird'), 'ku₆': ('рыба', 'fish'), 'tug₂': ('ткань', 'cloth')}
NUMERALS = [('1(DIŠ)', 1), ('2(DIŠ)', 2), ('3(DIŠ)', 3), ('4(DIŠ)', 4), ('5(DIŠ)', 5), ('6(DIŠ)', 6), ('7(DIŠ)', 7), ('8(DIŠ)', 8), ('9(DIŠ)', 9),
            ('1(U)', 10), ('2(U)', 20), ('3(U)', 30), ('4(U)', 40), ('5(U)', 50), ('1(GEŠ₂)', 60)]
# core verbs table: (infinitive, ru, en, past, present, imperative) — teaching order, not corpus statistics
TOPV = [
    ('alākum', 'идти', 'to go', 'illik', 'illak', 'alik'), ('qabûm', 'говорить', 'to say', 'iqbi', 'iqabbi', 'qibi'), ('epēšum', 'делать', 'to do, make', 'īpuš', 'ippuš', 'epuš'),
    ('nadānum', 'давать', 'to give', 'iddin', 'inaddin', 'idin'), ('leqûm', 'брать', 'to take', 'ilqe', 'ileqqe', 'leqe'), ('amārum', 'видеть', 'to see', 'īmur', 'immar', 'amur'),
    ('šemûm', 'слышать', 'to hear', 'išme', 'išemme', 'šime'), ('akālum', 'есть', 'to eat', 'īkul', 'ikkal', 'akul'), ('šatûm', 'пить', 'to drink', 'išti', 'išatti', 'šiti'),
    ('šaṭārum', 'писать', 'to write', 'išṭur', 'išaṭṭar', 'šuṭur'), ('wašābum', 'сидеть, жить', 'to sit, dwell', 'ūšib', 'uššab', 'tišab'), ('waṣûm', 'выходить', 'to go out', 'ūṣi', 'uṣṣi', 'ṣi'),
    ('erēbum', 'входить', 'to enter', 'īrub', 'irrub', 'erub'), ('tārum', 'возвращаться', 'to return', 'itūr', 'itâr', 'tūr'), ('mâtum', 'умирать', 'to die', 'imūt', 'imât', 'mūt'),
    ('balāṭum', 'жить', 'to live', 'ibluṭ', 'iballuṭ', 'buluṭ'), ('šapārum', 'посылать, писать', 'to send', 'išpur', 'išappar', 'šupur'), ('rakābum', 'ездить', 'to ride', 'irkab', 'irakkab', 'rikab'),
    ('ṣabātum', 'хватать', 'to seize', 'iṣbat', 'iṣabbat', 'ṣabat'), ('parāsum', 'решать', 'to decide', 'iprus', 'iparras', 'purus'), ('šakānum', 'класть, ставить', 'to place', 'iškun', 'išakkan', 'šukun'),
    ('banûm', 'строить, создавать', 'to build', 'ibni', 'ibanni', 'bini'), ('idûm', 'знать', 'to know', 'īde', 'īde', ''), ('īšûm', 'иметь', 'to have', 'īšu', 'īšu', ''),
]
