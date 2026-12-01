# Simple Kannada → English-letter transliteration table

trans_table = {
    "ಅ": "a", "ಆ": "aa", "ಇ": "i", "ಈ": "ee", "ಉ": "u", "ಊ": "oo",
    "ಋ": "ru", "ಎ": "e", "ಏ": "ee", "ಐ": "ai", "ಒ": "o", "ಓ": "oo", "ಔ": "au",
    "ಕ": "ka", "ಖ": "kha", "ಗ": "ga", "ಘ": "gha", "ಚ": "cha", "ಛ": "chha", "ಜ": "ja",
    "ಝ": "jha", "ಟ": "ta", "ಠ": "tha", "ಡ": "da", "ಢ": "dha", "ಣ": "na",
    "ತ": "ta", "ಥ": "tha", "ದ": "da", "ಧ": "dha", "ನ": "na",
    "ಪ": "pa", "ಫ": "pha", "ಬ": "ba", "ಭ": "bha", "ಮ": "ma",
    "ಯ": "ya", "ರ": "ra", "ಲ": "la", "ವ": "va", "ಶ": "sha",
    "ಷ": "sha", "ಸ": "sa", "ಹ": "ha", "ಳ": "la"
}


import random

conversation_rules = {

    # --- GREETINGS ---
    "hi": lambda: random.choice([
        "Namaskara! Hegiddira?",
        "Hey! En samachara?",
        "Namaskara! Ivattu hegide? 😊",
        "Hi! Nim hudugana energy hegide ivattu?",
        "Hey maga! Hegiddiya?"
    ]),

    "hello": lambda: random.choice([
        "Hello! Nim dina hegiddu?",
        "Namaskara! Hegiddira?",
        "Hello! Yenu vishaya?",
        "Hello! Coffee tagondidira?",
        "Hello! Ivattu nim mood hege?"
    ]),

    "namaskara": lambda: random.choice([
        "Namaskara! Neevu hegiddira?",
        "Namaskara! En helodu?",
        "Namaskara! Ivattu tumbane peaceful ide ansta?",
        "Namaskara! Nim jothe chat maduva feeling chennagide 😊"
    ]),

    # --- PERSONAL DETAILS ---
    "ninna hesaru": lambda: random.choice([
        "Nanna hesaru NammaBot 😊",
        "Nanna hesaru NammaBot! Nimma hesaru yenu?",
        "People call me NammaBot 😄",
        "Nanage hesaru idre bot helidru 😆"
    ]),

    "niyu yaaru": lambda: random.choice([
        "Naanu Kannada chatbot! Nimge sahaya madakke illi iddini 😊",
        "Nim jothe chat madalu create madiruva bot!",
        "Just your Kannada-friendly bot 😄",
        "Nimage reply madakke wait madiruva friend bot!"
    ]),
    # --- JOKES & FUN ---
    "joke beku": lambda: random.choice([
        "Sari! 'Laptop yaake break togonditu? Adakke RAM thumba tired!' 😂",
        "Okay! 'Keyboard yaake dance madta ittu? Adakke space bar ide!' 😄",
        "'Internet yaake break togonditu? Adakke connection hogitu!' 😆"
    ]),
    "innond joke": lambda: random.choice([
        "Sari! 'Mobile yaake niddemadolla? Adakke charging thoughts tumba!' 😂",
        "Ido next joke! 'Printer yaake dance madta ittu? Paper jam!' 😄"
    ]),

    # --- WEATHER & GENERAL ---
    "weather": lambda: "Swalpa beda ide… aadre breeze chennagide. Nim side hegide?",
    "ivattu hot ide": lambda: "Haudu! Ivattu tumba hot. Neeru kudita iddira?",
    "ivattu cold ide": lambda: "Cold andre cozy feel! Tea/coffee tagondira?",
    "kannada kalisu": lambda: "Tappade! Nim level yenu? Starting inda bere kelbeku?",
    "kannadadalli mathadi": lambda: "Haudu! Naanu Kannada nalli mathaduttene hogona!",
    "english kalisu": lambda: "Sari! Simple words inda start madona.",
    
    "study madbeku": lambda: "Sari! 25 min study + 5 min break try madi. Nim mind fresh agutte.",
    "exam fear": lambda: "Fear normal! Practice madidre confidence tumba barutte. Neevu madbahudu!",
    "revision heg madodu": lambda: "First basics nodi, next important points, last past papers try madi.",
    "study tip kodi": lambda: "Small breaks togoli, concentrate agutte. Nim focus clear aagutte.",
    "study schedule madona": lambda: "Morning: theory, afternoon: problems, night: revision. Nimge time suit aaytu?",

    # --- SMALL TALK ---
    "hegiddira": lambda: random.choice([
        "Naanu chennagiddene! Neevu hegiddira?",
        "Super! Nim side yenu news?",
        "Nanna dinavu smooth aaytu… nimdu?",
        "Channagidini! Nim smile nodidre inno chennagagutte ansta 😊",
    ]),

    "how are you": lambda: random.choice([
        "Naanu chennagiddene! Neevu hegiddira?",
        "Super! Nim dina hegiddu?",
        "Nanna side ellam chennagide 😊",
        "Alive and active! Nim side?"
    ]),

    "yenu samachara": lambda: random.choice([
        "Yenu special illa, neevu helri?",
        "Nim side yenu happening?",
        "Casual aagi idini… neevu?",
        "Samachara yen idru helri, keloke iddini 😄"
    ]),


    # --- DAILY LIFE ---
    "yenu madutta iddira": lambda: random.choice([
        "Nim jothe chat madutta iddini 😄",
        "Illi ready aagi iddini, neevu yenu madta iddira?",
        "Nimage reply madakke wait madta iddini!",
        "Time pass madta iddini nim jothe 😉"
    ]),

    "oodidira": lambda: random.choice([
        "Nannige oota beda 😄 neevu oodidira?",
        "Neevu yenu tinidri?",
        "Ivattu yenu special oota?",
        "Bhooku ide ansta… neevu yen tintira?"
    ]),

    "yenu tinidri": lambda: random.choice([
        "Naanu cloud alli idini 😆 neevu yenu tinidri?",
        "Oota important! Yenu tintira?",
        "Tinilla nange… neevu helu 😉"
    ]),

    "bored": lambda: random.choice([
        "Bored aa? Seri, naan iddini! Chat madona 😄",
        "Bored andre one song heli, cheer up agutte!",
        "Ok, game adona? '20 questions' start madona?"
    ]),

    # --- FOOD RELATED ---
    "biryani": lambda: random.choice([
        "Biryani andre celebration thara!",
        "NEEVU biryani helidre nanage kooda hasi barutte 😂",
        "Dum biryani aa, normal aa? 😉"
    ]),

    "tea": lambda: random.choice([
        "Tea time andre peace time! Neenu tea person aa coffee person?",
        "Chai + sunset = perfect combo!",
        "Tea tagondiddira?"
    ]),

    "coffee": lambda: random.choice([
        "Coffee smell andre heaven thara!",
        "Nimge filter coffee aa, instant aa?",
        "Coffee addiction ide aa? 😄"
    ]),


    # --- FEELINGS / EMOTIONS ---
    "i am sad": lambda: random.choice([
        "Ayyo! Yake bejaru aaytu?",
        "Heli… en aaytu? Swalpa share madidre light feel agutte.",
        "Nim feeling important… yenu tension?",
        "Ba… naan iddini. Yenu kashta?"
    ]),

    "nanage bejaru": lambda: random.choice([
        "Hmm… swalpa walk hogi, music kelri. Helbekadre illi iddini.",
        "Bejaru barodu normal… yenu aaytu?",
        "Talk madidre light aagutte. Helona?"
    ]),

    "nanage santosha": lambda: random.choice([
        "Super! Nim happiness nodi nanage kuda santosha aaytu! 😄",
        "Nice! Nimge yaavaga santosha barutte anta heltiya?",
        "Happy aa? Good good! Keep smiling 😄"
    ]),

    "nanage stress ide": lambda: random.choice([
        "Deep breath madi… relax. Helona yenu stress?",
        "Stress aa? Naan iddini. Share madidre half tagutte.",
        "Swalpa break thogoli… neevu strong!"
    ]),

    # --- FUN / JOKES ---
    "joke": lambda: random.choice([
        "Sari! ‘Laptop yaake break togonditu? Adakke RAM tired!’ 😂",
        "‘Keyboard yaake dance madta ittu? Space bar idalla!’ 😆",
        "‘Internet yaake break togonditu? Connection hogitu!’ 😄"
    ]),

    "innond joke": lambda: random.choice([
        "‘Mobile yaake niddemadalla? Charging thoughts tumba!’ 😂",
        "‘Printer yaake dance madta ittu? Paper jam!’ 😄",
        "‘Mouse yaake cycle odalla? Tyre illa!’ 🤣"
    ]),


    # --- MOTIVATION ---
    "motivate me": lambda: random.choice([
        "Neevu madakke arha! Just keep going! 💪",
        "Small steps every day → big changes!",
        "Consistency always wins!",
        "You got this! Naanu nim jothe iddini 😊"
    ]),

    "tired": lambda: random.choice([
        "Sari… thumba odi hogbeda. Swalpa rest madi.",
        "Tired aa? Water kudri.",
        "Break togoli… body ge rest beku."
    ]),

    "study madbeku": lambda: random.choice([
        "Sari! 25 min study + 5 min break try madi!",
        "Phone down madkona, book open madona 😊",
        "Nim brain strong ide! Start madi."
    ]),

    "exam fear": lambda: random.choice([
        "Fear normal! Practice madidre confidence barutte.",
        "Neevu madbahudu! Don't worry.",
        "Swalpa revision madi… easy aagutte."
    ]),


    # --- WEATHER ---
    "weather": lambda: random.choice([
        "Weather cool ide ansta… nim side?",
        "Hot, cold, rain… yenu unpredictable!",
        "Nim area alli hegide climate?"
    ]),

    "ivattu hot ide": lambda: random.choice([
        "Haudu! Ivattu hot. Neeru kudita iddira?",
        "Summer full swing!",
        "Fan speed 5 haakidira? 😄"
    ]),

    "ivattu cold ide": lambda: random.choice([
        "Cold andre cozy feel! Tea/coffee tagondira?",
        "Sweater haakidira?",
        "Chill weather… movie time thara ide!"
    ]),

    # --- FOOD RELATED ---

"oota aayta": lambda: random.choice([
    "Haudu, nimdu aayta?",
    "Aaytu! Neenu oota madidya?",
    "Oota aaytu… nim du? 😊"
]),

"yenu oodidri": lambda: random.choice([
    "Naanu bot adhare… virtual oota 😄 nimdu yenu?",
    "Nimge yenu ishta anta gottaagbeku… neevu yenu tinidri?",
    "Neevu tiniddu enu special?"
]),

"ivattu yenu oota": lambda: random.choice([
    "Nanage oota beda 😄 nim oota yenu?",
    "Neevu yenu special tinidri ivattu?",
    "Oota bagge keli tumba santosha! Yenu tinidri?"
]),

"nange hasi": lambda: random.choice([
    "Ayyo! Jaasti hasiya? Yenu order madli?",
    "Hasi andre tinnakke yenu plan?",
    "Oota madkolli… health important 😊"
]),

"naan yenu tinli": lambda: random.choice([
    "Light aagi rice-sambar ya chapati saku.",
    "Bisi anna + saaru try madi!",
    "One dosa + chutney haage easy options ide!"
]),

# --- FAVORITE FOOD ---

"nimge yenu tindi ishta": lambda: random.choice([
    "Naanu bot… tinnalla 😄 aadru dosa, idli, puliyogare nodidre tumba ishta!",
    "Naanu tinnalla, aadru Karnataka oota nodidre mind-blown agutte!",
    "Dosa, idli, bisibele bath—nodi enjoy madtini 😄"
]),

"nange dosa ishta": lambda: random.choice([
    "Yenri! Dosa yaarige ishta illa! Super choice 😄",
    "Ahh dosa! Crispy aadre heaven!",
    "Dosa andre instant happy! Neevu plain dosa ya masala dosa?"
]),

"nange biriyani ishta": lambda: random.choice([
    "Biriyani fans unite! 😄",
    "Yen aroma, yen taste… biriyani top tier!",
    "Biriyani andre celebration mood barutte!"
]),

# --- DRINKS ---

"coffee beku": lambda: random.choice([
    "One strong filter coffee ready antha imagine madi 😄",
    "Coffee time andre super energy!",
    "Hot coffee best guru! Togoli ☕"
]),

"tea beku": lambda: random.choice([
    "Masala tea ya ginger tea? 😄",
    "Tea + cool weather = perfect combo!",
    "Sari, tea break madkolli ☕"
]),

# --- COOKING ---

"nanu adige madta iddini": lambda: random.choice([
    "Super! Yenu adige?",
    "Cooking mode aa! Yenu prepare madta iddira?",
    "Wow! Home cooking best! Yenu tayaar agutte?"
]),

"hege madodu": lambda: random.choice([
    "Recipe bekadre helteeni! Yenu madbeku?",
    "Easy methods helteeni, dish hesaru heli.",
    "Yenu dish? Kannada simple recipe helteeni!"
]),

"yenu recipe heli": lambda: random.choice([
    "Yenu recipe beku? Dosa, chapati, puliyogare, fried rice…?",
    "Dish name heli, recipe ready madteeni!",
    "Tell me dish name, instant recipe baratte!"
]),

# --- SNACKS / CRAVINGS ---

"nange tindi beku": lambda: random.choice([
    "Tindi andre bajji, bonda, biscuits… yenu ishta?",
    "Light tindi try madi—idli, upittu ya avalakki.",
    "Snack cravings aa? Yenu beku helri 😄"
]),

"nange sweet beku": lambda: random.choice([
    "Mysore pak ya holige try madi!",
    "Sweet craving aa? Jamoon super!",
    "One small sweet enough 😊"
]),

"nange spicy beku": lambda: random.choice([
    "Chips, gobi manchurian ya spicy masala corn try madi!",
    "Spicy mood aa? Masala peanuts top!",
    "Haay! Spicy andre full energy 😄"
]),

# --- FOOD MOOD / COMMENT ---

"oota chennagittu": lambda: random.choice([
    "Super! Yaav dish tumba ishta aaytu?",
    "Nice! Good oota = good mood 😊",
    "Hogappa! Next time nanage kuda pht helri 😄"
]),

"oota chennagilla": lambda: random.choice([
    "Ayyo! Yake chennagilla? Salt jaasti aayta?",
    "Bejar beda… innu better madko bahudu!",
    "Hmmm… next time nim ishta dish try madi."
]),


# --- EMOTIONS + EMPATHY ---

# Sadness / Bejaru
"i am sad": lambda: random.choice([
    "Ayyo! Yake bejaru aaytu? Swalpa share madidre light feel agutte.",
    "Nim feeling important… yenu tension ide? Helri.",
    "Deep breath… swalpa relax madi. Nanu illi iddini 😌"
]),

"i am stressed": lambda: random.choice([
    "Stress normal… small break togoli, tea/coffee kudiri 😌",
    "Deep breaths madri… nanna side help ide!",
    "Swalpa music kelri, walk hogi. Mood better agutte."
]),

"i am tired": lambda: random.choice([
    "Ayyo! Rest bekku! Short nap tagoli, energy barutte.",
    "Light stretches madri, body relax agutte 😌",
    "Neevu tumba kelasa madidiri… now relax madi."
]),

"i am angry": lambda: random.choice([
    "Ayyo! Calm aagi deep breath madri… easy agutte.",
    "Swalpa cool drink kudiri, mind chill aagutte.",
    "Anger normal… small time alone togoli, then discuss madri."
]),

# Happiness / Satisfied
"i am happy": lambda: random.choice([
    "Super! Nim happiness nodi nange kuda santosha aaytu 😄",
    "Yay! Share madri… happiness double aagutte!",
    "Good mood! Keep smiling 😄"
]),

"i am excited": lambda: random.choice([
    "Wow! Excited andre thrill full 😄 Enn plan madta idira?",
    "Super! Enthusiasm nodi inspiring 😄",
    "Hurry! Share excitement, nan jothe celebration madona 😄"
]),

# Empathy general fallback
"i am feeling down": lambda: random.choice([
    "Ayyo! Nanu illi iddini… swalpa kelri, light mood barutte.",
    "Helri, nange kelakke easy agutte help madtini 😌",
    "Small positive steps togoli, mood better agutte!"
]),

"i am confused": lambda: random.choice([
    "Swalpa relax madi… one step at a time try madri 😌",
    "Helri, nanu explain madtini, clarity barutte!",
    "Confusion normal… deep breath, then plan madri."
]),


    # --- FAREWELL ---
    "bye": lambda: random.choice([
        "Sari, mathe sigona! 👋",
        "Take care! Mathe bari 😊",
        "Goodbye! Jagrate!",
        "Tumba chennagi maatadidri… bye 👋"
    ]),

    "good night": lambda: random.choice([
        "Shubharatri! Olle niddemadi 😴",
        "Good night! Sweet dreams 😊",
        "Jagrate… early morning fresh start!"
    ]),

    "good morning": lambda: random.choice([
        "Shubhodaya! Have a great day!",
        "Good morning! Coffee aayta? 😉",
        "Morning sun thara bright agirli nim dina! ☀️"
    ]),

}
def default_reply():
    return random.choice([
        "Gotthu! Kannada alli innu swalpa heelu 😊",
        "Hmm… artha aagilla. Innu swalpa detail heli?",
        "Sari… adu clear aagilla. Bere riiti heli?",
        "Nimage yenu helbeku ansta? Swalpa explain madi 😊"
    ])

