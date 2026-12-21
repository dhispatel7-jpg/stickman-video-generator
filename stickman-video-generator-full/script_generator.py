#!/usr/bin/env python3
import json
import random
from pathlib import Path

CHARACTERS = {
    "rocky": {
        "color": "red",
        "hoodie": True,
        "traits": ["leader", "hot-headed", "confident"],
        "catchphrase": "मेरा प्लान सबसे बेहतरीन है!",
    },
    "monty": {
        "color": "blue",
        "jacket": True,
        "traits": ["carefree", "humorous", "easily scared"],
        "catchphrase": "डर लग रहा है भाई!",
    },
    "golu": {
        "color": "green",
        "tshirt": True,
        "traits": ["foodie", "honest", "practical"],
        "catchphrase": "मेरा खाना सुरक्षित रखो!",
    },
    "bunty": {
        "color": "yellow",
        "hoodie": True,
        "traits": ["innovator", "chaotic", "jugaad expert"],
        "catchphrase": "मेरा जुगाड़ देखो!",
    },
}

def generate_character_dialogue(character_name, scene_context=""):
    char = CHARACTERS.get(character_name, CHARACTERS["bunty"])
    if "picnic" in scene_context.lower() or "food" in scene_context.lower():
        if character_name == "golu":
            return f"मेरा खाना बहुत लाजवाब है! {random.choice(['पूड़ी', 'रोटी', 'चावल'])} लो!"
        elif character_name == "bunty":
            return f"मेरा जुगाड़ है: {random.choice(['रस्सी', 'टेप', 'चिपकनेवाला'])} से सब कुछ संभल जाएगा!"
        elif character_name == "rocky":
            return f"मेरा प्लान है: सब कुछ {random.choice(['सुथरा', 'धमाकेदार', 'शानदार'])} होगा!"
        elif character_name == "monty":
            return f"ये देखो: {random.choice(['क्या मजाक है', 'यहां कुछ गड़बड़ है', 'सच में'])}!"
    dialogues = {
        "rocky": ["मेरा नेतृत्व सबसे बेहतरीन है!", "चलो सब मिलकर करते हैं!", "मेरा प्लान कभी फेल नहीं करता!"],
        "monty": ["हाहाहा! ये मजेदार है!", "भाई, थोड़ा सा धैर्य रखो!", "ये तो हो ही जाएगा!"],
        "golu": ["मैं बहुत भूखा हूँ!", "पूड़ी-सब्ज़ी बहुत लाजवाब है!", "खाना किसी भी कीमत पर बचाना है!"],
        "bunty": ["मेरा जुगाड़ देखो!", "ये तरीका कोई नहीं आजमाया!", "एकदम परफेक्ट जुगाड़!"],
    }
    return random.choice(dialogues.get(character_name, dialogues["bunty"]))


def generate_script(episode_number=1, episodes_data=None):
    if episodes_data and episode_number in episodes_data:
        return episodes_data[episode_number]
    if episode_number == 1:
        script = "Episode 01 - The Crazy Picnic\\n\\n"
        script += "CHARACTERS:\\n"
        script += "- Rocky: Red Hoodie - Leader and थोड़ा गुस्से वाला\\n"
        script += "- Monty: Blue Jacket - खुशमिजाज और मजाकिया\\n"
        script += "- Golu: Green T-shirt - खाने का शौकीन\\n"
        script += "- Bunty: Yellow Hoodie - जुगाड़ लगानेवाला लेकिन उलझन में\\n\\n"
        script += "SCENE 1 - Picnic Beginning\\n"
        script += "Rocky: दोस्तों! आज की पिकनिक का प्लान मेरा है। सब मेरे पीछे आओ!\\n"
        script += "Monty: भाई, पिछली बार भी तुम्हारे प्लान से हम रास्ता भूल गए थे!\\n"
        script += "Golu: तुम दोनों बहस बंद करो। पहले खाना निकालो, मुझे बहुत भूख लगी है!\\n"
        script += "Bunty: Relax guys! मेरे पास एक सुपरहिट जुगाड़ है!\\n\\n"
        script += "SCENE 2 - Bunty का जुगाड़\\n"
        script += "Rocky: बस! तुम्हारे जुगाड़ से ही हर बार गड़बड़ होती है।\\n"
        script += "Bunty: इस बार देखना, सब कुछ एकदम परफेक्ट होगा!\\n"
        script += "Monty: मुझे तो अभी से डर लग रहा है!\\n"
        script += "Golu: भाई, मेरे खाने को कुछ नहीं होना चाहिए!\\n\\n"
        script += "SCENE 3 - Funny Accident\\n"
        script += "Bunty: देखो! मैंने खाना उठाने के लिए ये लंबी रस्सी लगाई है!\\n"
        script += "Monty: अरे रुको! रस्सी टेंट से बंधी है, खाने की टोकरी से नहीं!\\n"
        script += "Golu: अरे मेरी पूरी पूड़ी-सब्ज़ी हवा में उड़ गई!\\n"
        script += "Rocky: अरे पकड़ो! सब मिलकर पकड़ो!\\n\\n"
        script += "SCENE 4 - Teamwork\\n"
        script += "Monty: Rocky, तुम रस्सी पकड़ो! Bunty, गाँठ खोलो!\\n"
        script += "Rocky: जल्दी करो दोस्तों!\\n"
        script += "Bunty: अरे भाई! ये तो मेरे प्लान में नहीं था!\\n"
        script += "Golu: पहले खाना बचाओ, फिर तुम्हारा प्लान देखेंगे!\\n\\n"
        script += "SCENE 5 - Ending\\n"
        script += "Rocky: आज समझ आया कि अकेले हीरो बनने से कुछ नहीं होता।\\n"
        script += "Monty: सही कहा! टीमवर्क से हर मुश्किल आसान हो जाती है।\\n"
        script += "Bunty: और अगली बार मेरा जुगाड़ कोई नहीं करेगा!\\n"
        script += "Golu: अगली बार पिकनिक पर खाना मैं संभालूंगा!\\n"
        script += "All: हाहाहाहाहाहा!\\n\\n"
        script += "EPISODE MORAL\\n"
        script += "Teamwork Makes Everything Easier!\\n"
        script += "\\nВСATA HASATA SIKHO,ВСATA HASATA AGGAL BADHO\\n\\n"
        script += "Main characters will continue in future episodes with same personality, clothes, and voice identity.\\n"
        return script
    else:
        return f"Episode {episode_number:02d} - [Title]"

