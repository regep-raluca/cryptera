from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.types import DomainDict
from rasa_sdk import Action
from actions.constants import FOUNDATIONS_KB, SYMMETRIC_KB, HASH_KB, ALGORITHM_ATTRIBUTES, HASH_ATTRIBUTES, ASYMMETRIC_KB, RSA_KEY_ATTRIBUTES, RSA_DSA_ATTRIBUTES
import json
import paramiko
import random
import re
import os
import shlex

class ActionExplainAdversaryCapabilities(Action):
    def name(self) -> Text:
        return "action_explain_adversary_capabilities"

    def run(
        self, 
        dispatcher: CollectingDispatcher, 
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("security_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        comp_data = FOUNDATIONS_KB.get("comparatie cpa cca")
        if comp_data and any(root in full_text for root in comp_data["roots"]):
            found_key = "comparatie cpa cca"

        if not found_key:
            enum_data = FOUNDATIONS_KB.get("categorii de adversari")
            if enum_data and any(root in full_text for root in enum_data["roots"]):
                found_key = "categorii de adversari"

        if not found_key and entities:
            raw_ent = entities[0].lower().strip()
            for key, data in FOUNDATIONS_KB.items():
                if raw_ent == key or any(root in raw_ent for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in FOUNDATIONS_KB.items():
                if key in ("comparatie cpa cca", "categorii de adversari"):
                    continue
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if found_key:
            result = FOUNDATIONS_KB[found_key]["text"]
            response_text = random.choice(result) if isinstance(result, list) else result
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact conceptul la care te referi. "
                     "Vrei să discutăm despre capabilitățile adversarului, "
                     "tipurile de adversari sau modelele CPA și CCA?"
            )

        return []
    
class ActionExplainAttackTypes(Action):
    def name(self) -> Text:
        return "action_explain_attack_types"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("security_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        if entities:
            raw_ent = entities[0].lower().strip()
            for key, data in FOUNDATIONS_KB.items():
                if raw_ent == key or any(root in raw_ent for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in FOUNDATIONS_KB.items():
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if found_key:
            result = FOUNDATIONS_KB[found_key]["text"]
            response_text = random.choice(result) if isinstance(result, list) else result
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact tipul de atac la care te referi. "
                     "Vrei să discutăm despre atacuri pasive sau atacuri active?"
            )

        return []
    
class ActionExplainSecurityConcept(Action):
    def name(self) -> Text:
        return "action_explain_security_concept"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("security_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        if entities:
            raw_ent = entities[0].lower().strip()
            for key, data in FOUNDATIONS_KB.items():
                if raw_ent == key or any(root in raw_ent for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in FOUNDATIONS_KB.items():
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if found_key:
            result = FOUNDATIONS_KB[found_key]["text"]
            response_text = random.choice(result) if isinstance(result, list) else result
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact conceptul la care te referi. "
                     "Vrei să discutăm despre confidențialitate, integritate, "
                     "disponibilitate, autentificare, non-repudiere sau intimitate?"
            )

        return []
    
class ActionExplainSecurityModels(Action):
    def name(self) -> Text:
        return "action_explain_security_models"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("security_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        if entities:
            raw_ent = entities[0].lower().strip()
            for key, data in FOUNDATIONS_KB.items():
                if raw_ent == key or any(root in raw_ent for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in FOUNDATIONS_KB.items():
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if found_key:
            result = FOUNDATIONS_KB[found_key]["text"]
            response_text = random.choice(result) if isinstance(result, list) else result
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact modelul la care te referi. "
                     "Vrei să discutăm despre triada CIA sau modelul PAIN?"
            )

        return []
    
class ActionExplainSymmetricConcept(Action):
    def name(self) -> Text:
        return "action_explain_symmetric_concept"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("crypto_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        confusion_data = SYMMETRIC_KB.get("confuzie")
        if confusion_data and any(root in full_text for root in confusion_data["roots"]):
            found_key = "confuzie"

        if not found_key:
            diffusion_data = SYMMETRIC_KB.get("difuzie")
            if diffusion_data and any(root in full_text for root in diffusion_data["roots"]):
                found_key = "difuzie"

        if not found_key and entities:
            raw_entity = entities[0].lower().strip()
            for key, data in SYMMETRIC_KB.items():
                if raw_entity == key or any(root in raw_entity for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in SYMMETRIC_KB.items():
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if found_key:
            result = SYMMETRIC_KB[found_key]["text"]
            response_text = random.choice(result) if isinstance(result, list) else result
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact conceptul la care te referi. "
                     "Vrei să discutăm despre cifruri simetrice, "
                     "block ciphers, stream ciphers, confuzie sau difuzie?"
            )

        return []
    
class ActionCompareConfusionDiffusion(Action):
    def name(self) -> Text:
        return "action_compare_confusion_diffusion"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("crypto_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        comp_data = SYMMETRIC_KB.get("confuzie și difuzie")
        if comp_data: 
            if any(root in full_text for root in comp_data["roots"]):
                found_key = "confuzie și difuzie"
            else:
                has_confusion = any(root in full_text for root in SYMMETRIC_KB["confuzie"]["roots"])
                has_diffusion = any(root in full_text for root in SYMMETRIC_KB["difuzie"]["roots"])

                if has_confusion and has_diffusion:
                    found_key = "confuzie și difuzie"
        
        if not found_key and entities:
            raw_ent = entities[0].lower().strip()
            for key, data in SYMMETRIC_KB.items():
                if raw_ent == key or any(root in raw_ent for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in SYMMETRIC_KB.items():
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if found_key:
            result = SYMMETRIC_KB[found_key]["text"]

            if isinstance(result, list):
                response_text = random.choice(result)
            else:
                response_text = result
               
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact conceptul la care te referi. "
                     "Vrei să discutăm despre diferențele între confuzie și difuzie? "
            )

        return []
    
class ActionExplainSymmetricAlgorithm(Action):
    def name(self) -> Text:
        return "action_explain_symmetric_algorithm"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("crypto_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        if entities:
            raw_ent = entities[0].lower().strip()
            for key, data in SYMMETRIC_KB.items():
                if raw_ent == key or any(root in raw_ent for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in SYMMETRIC_KB.items():
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if found_key:
            result = SYMMETRIC_KB[found_key]["text"]

            if isinstance(result, list):
                response_text = random.choice(result)
            else:
                response_text = result
               
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact algoritmul la care te referi. "
                     "Vrei să discutăm despre AES (Advanced Encryption Standard), "
                     "DES (Data Encryption Standard), 3DES (Triple DES) sau OTP (One-Time Pad)?"
            )

        return []

class ActionExplainSymmetricEvolution(Action):
    def name(self) -> Text:
        return "action_explain_symmetric_evolution"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("crypto_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        evolution_data = SYMMETRIC_KB.get("evolutia algoritmilor simetrici")
        if evolution_data and any(root in full_text for root in evolution_data["roots"]):
           found_key = "evolutia algoritmilor simetrici"

        if not found_key and entities:
            raw_ent = entities[0].lower().strip()
            for key, data in SYMMETRIC_KB.items():
                if raw_ent == key or any(root in raw_ent for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in SYMMETRIC_KB.items():
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            found_key = "evolutia algoritmilor simetrici"

        if found_key:
            result = SYMMETRIC_KB[found_key]["text"]

            if isinstance(result, list):
                response_text = random.choice(result)
            else:
                response_text = result
               
            dispatcher.utter_message(text=response_text)

        return []
    
class ActionExplainFeistel(Action):
    def name(self) -> Text:
        return "action_explain_feistel"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("crypto_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        feistel_data = SYMMETRIC_KB.get("rețea feistel")
        if feistel_data and any(root in full_text for root in feistel_data["roots"]):
            found_key = "rețea feistel"

        if not found_key and entities:
            raw_ent = entities[0].lower().strip()
            for key, data in SYMMETRIC_KB.items():
                if raw_ent == key or any(root in raw_ent for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in SYMMETRIC_KB.items():
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            found_key = "rețea feistel"

        result = SYMMETRIC_KB[found_key]["text"]
        response_text = random.choice(result) if isinstance(result, list) else result
        dispatcher.utter_message(text=response_text)

        return []
    
class ActionExplainOperationModes(Action):
    def name(self) -> Text:
        return "action_explain_operation_modes"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("crypto_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        cbc_data = SYMMETRIC_KB.get("cbc")
        if cbc_data and any(root in full_text for root in cbc_data["roots"]):
            found_key = "cbc"

        if not found_key:
            ecb_data = SYMMETRIC_KB.get("ecb")
            if ecb_data and any(root in full_text for root in ecb_data["roots"]):
                found_key = "ecb"

        if not found_key and entities:
            raw_ent = entities[0].lower().strip()
            for key, data in SYMMETRIC_KB.items():
                if raw_ent == key or any(root in raw_ent for root in data["roots"]):
                    found_key = key
                    break

        if not found_key:
            for key, data in SYMMETRIC_KB.items():
                if any(root in full_text for root in data["roots"]):
                    found_key = key
                    break

        if found_key:
            result = SYMMETRIC_KB[found_key]["text"]

            if isinstance(result, list):
                response_text = random.choice(result)
            else:
                response_text = result
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact conceptul la care te referi. "
                    "Vrei să discutăm despre modurile de operare CBC (Cipher Block Chaining)"
                    "sau ECB (Electronic Codebook)?"
                )

        return []

class ActionCompareAlgorithm(Action):
    def name(self) -> Text:
        return "action_compare_symmetric_algorithm"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("crypto_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()
        normalized = full_text.replace(" ", "").replace("-", "")

        found_keys = []

        for entity in entities:
            raw_entity = entity.lower().strip().replace(" ", "").replace("-", "")
            for key in ["3des", "aes", "des"]:
                if key in raw_entity and key not in found_keys:
                    found_keys.append(key)

        if len(found_keys) < 2:
            for key in ["3des", "aes", "des"]:
                if key in normalized and key not in found_keys:
                    found_keys.append(key)

        if len(found_keys) >= 2:
            algorithms_data = [ALGORITHM_ATTRIBUTES[k] for k in found_keys]

            participants = ", ".join([d['name'] for d in algorithms_data[:-1]]) + " și " + algorithms_data[-1]['name']
            intro = f"Iată analiza comparativă între {participants}:\n"

            key_points = (
                f"• Securitate: " + " vs ".join([f"{d['name']} ({d['security'].lower()})" for d in algorithms_data]) + ".\n"
                f"• Dimensiune Bloc: " + " vs ".join([d['block_size'].lower() for d in algorithms_data]) + ".\n"
                f"• Lungime Cheie: " + " vs ".join([d['key_size'].lower() for d in algorithms_data]) + ".\n"
                f"• Viteză: " + " vs ".join([d['speed'].lower() for d in algorithms_data]) + ".\n"
            )

            if "aes" in found_keys:
                conclusion = "Concluzie: AES rămâne standardul recomandat datorită eficienței sale superioare și securității moderne.\n"
            else:
                conclusion = "Concluzie: Dintre opțiunile legacy, 3DES este mai sigur, dar mult mai lent decât DES.\n"

            cta = "👉 Test practic: Poți vedea aceste diferențe de performanță chiar acum! Rulează un benchmark pentru acești algoritmi în dashboard și observă graficul comparativ."

            dispatcher.utter_message(text=intro + key_points + conclusion + cta)

        elif len(found_keys) == 1:
            dispatcher.utter_message(
                text=f"Am identificat că vrei o comparație pentru {found_keys[0].upper()}, dar cu ce alt algoritm dorești să îl compar? (ex: AES, DES sau 3DES)"
            )
        else:
            dispatcher.utter_message(
                text="Nu am identificat algoritmii pentru comparație. Te rog specifică cel puțin doi algoritmi (ex: AES, DES, 3DES)."
            )

        return []

class ActionExplainHashConcept(Action):
    def name(self) -> Text:
        return "action_explain_hash_concept"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        for key, data in HASH_KB.items():
            if any(root in full_text for root in data["roots"]):
                found_key = key
                break

        if found_key:
            result = HASH_KB[found_key]["text"]

            if isinstance(result, list):
                response_text = random.choice(result)
            else:
                response_text = result
               
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact conceptul la care te referi. "
                     "Vrei să discutăm despre definiția, proprietățile sau "
                     "aplicațiile funcțiilor hash?"
            )

        return []
    
class ActionExplainHashAlgorithm(Action):
    def name(self) -> Text:
        return "action_explain_hash_algorithm"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        full_text = tracker.latest_message.get('text', '').lower().strip()
        normalized = full_text.replace(" ", "").replace("-", "")

        found_key = None

        if "sha512" in normalized or "securehashalgorithm512" in normalized or "sha5" in normalized.replace("12", "12"):
            found_key = "definitie_sha512"
        elif "sha256" in normalized or "securehashalgorithm256" in normalized:
            found_key = "definitie_sha256"
        elif "md5" in normalized or "messagedigest5" in normalized or "messagedigestalgorithm5" in normalized or "mdcinci" in normalized:
            found_key = "definitie_md5"

        if found_key:
            result = HASH_KB[found_key]["text"]
            response_text = random.choice(result) if isinstance(result, list) else result
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact algoritmul la care te referi. "
                     "Vrei să discutăm despre MD5 (Message Digest 5), "
                     "SHA-256 sau SHA-512 (Secure Hash Algorithm)?"
            )

        return []

class ActionCompareHashAlgorithms(Action):
    def name(self) -> Text:
        return "action_compare_hash_algorithm"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        entities = list(tracker.get_latest_entity_values("crypto_concept"))
        full_text = tracker.latest_message.get('text', '').lower().strip()
        normalized = full_text.replace(" ", "").replace("-", "")

        found_keys = []

        for entity in entities:
            raw_entity = entity.lower().strip().replace(" ", "").replace("-", "")
            for key, data in HASH_ATTRIBUTES.items():
                if raw_entity == key and key not in found_keys:
                    found_keys.append(key)

        if len(found_keys) < 2:
            for key in HASH_ATTRIBUTES.keys():
                if key in normalized and key not in found_keys:
                    found_keys.append(key)

        if len(found_keys) >= 2:
            algorithms_data = [HASH_ATTRIBUTES[k] for k in found_keys]

            participants = ", ".join([d['name'] for d in algorithms_data[:-1]]) + " și " + algorithms_data[-1]['name']
            intro = f"Iată analiza comparativă între {participants}:\n"

            def join_attr(key):
                return " vs ".join([d[key].lower() for d in algorithms_data])

            key_points = (
                f"• Securitate: " + " vs ".join([f"{d['name']} ({d['security'].lower()})" for d in algorithms_data]) + ".\n"
                f"• Dimensiune Digest: {join_attr('digest_size')}.\n"
                f"• Viteză: {join_attr('speed')}.\n"
            )

            if "sha512" in found_keys:
                conclusion = "Concluzie: SHA-512 oferă cel mai ridicat nivel de securitate, fiind recomandat pentru aplicații critice.\n"
            elif "sha256" in found_keys:
                conclusion = "Concluzie: SHA-256 reprezintă standardul actual recomandat, oferind un echilibru bun între securitate și performanță.\n"
            else:
                conclusion = "Concluzie: MD5 este considerat nesigur pentru aplicații criptografice moderne, fiind vulnerabil la atacuri de tip coliziune.\n"

            cta = "👉 Test practic: Poți vedea aceste diferențe de performanță chiar acum! Rulează un benchmark pentru acești algoritmi în dashboard și observă graficul comparativ."

            dispatcher.utter_message(text=intro + key_points + conclusion + cta)

        elif len(found_keys) == 1:
            dispatcher.utter_message(
                text=f"Am identificat că vrei o comparație pentru {found_keys[0].upper()}, dar cu ce alt algoritm dorești să îl compar? (ex: MD5, SHA-256 sau SHA-512)"
            )
        else:
            dispatcher.utter_message(
                text="Nu am identificat algoritmii pentru comparație. Te rog specifică cel puțin doi algoritmi (ex: MD5, SHA-256, SHA-512)."
            )

        return []
    
class ActionExplainMacConcept(Action):
    def name(self) -> Text:
        return "action_explain_mac_concept"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        full_text = tracker.latest_message.get('text', '').lower().strip()

        found_key = None

        is_hmac = "hmac" in full_text
        is_property = any(root in full_text for root in ["proprietati", "proprietăți", "caracteristici", "atribute", "trasaturi", "trăsături"])

        if is_hmac:
            found_key = "definitie_hmac"
        elif is_property:
            found_key = "proprietati_mac"
        else:
            found_key = "definitie_mac"

        if found_key:
            result = HASH_KB[found_key]["text"]
            response_text = random.choice(result) if isinstance(result, list) else result
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact conceptul la care te referi. "
                     "Vrei să discutăm despre MAC (Message Authentication Code), "
                     "proprietățile codurilor MAC sau despre HMAC (Hash-based Message Authentication Code)?"
            )

        return []
    
class ActionCompareHashMac(Action):
    def name(self) -> Text:
        return "action_compare_hash_mac"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        result = HASH_KB.get("diferenta_hash_mac", {}).get("text")

        if result:
            response_text = random.choice(result) if isinstance(result, list) else result
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am putut găsi informații despre diferența dintre funcțiile hash și MAC. "
                     "Vrei să discutăm despre MAC (Message Authentication Code) "
                     "sau despre funcțiile hash în general?"
            )

        return []
    
class ActionExplainAsymmetricConcept(Action):
    def name(self) -> Text:
        return "action_explain_asymmetric_concept"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        full_text = tracker.latest_message.get('text', '').lower().strip()
        normalized = full_text.replace(" ", "").replace("-", "")

        found_key = None

        for key, data in ASYMMETRIC_KB.items():
            if any(root.replace(" ", "").replace("-", "") in normalized for root in data["roots"]):
                found_key = key
                break

        if found_key:
            result = ASYMMETRIC_KB[found_key]["text"]

            if isinstance(result, list):
                response_text = random.choice(result)
            else:
                response_text = result

            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text="Nu am identificat exact conceptul la care te referi. "
                     "Vrei să discutăm despre cheia publică, cheia privată "
                     "sau schimbul de chei Diffie-Hellman?"
            )

        return []

class ActionExplainAsymmetricAlgorithm(Action):
    def name(self) -> Text:
        return "action_explain_asymmetric_algorithm"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        full_text = tracker.latest_message.get('text', '').lower().strip()
        normalized = full_text.replace(" ", "").replace("-", "")

        found_key = None

        for key, data in ASYMMETRIC_KB.items():
            if any(root.replace(" ", "").replace("-", "") in normalized for root in data["roots"]):
                found_key = key
                break

        if found_key:
            result = ASYMMETRIC_KB[found_key]["text"]
            response_text = random.choice(result) if isinstance(result, list) else result
            dispatcher.utter_message(text=response_text)
        else:
           dispatcher.utter_message(
                text="Nu am identificat exact algoritmul la care te referi. "
                     "Vrei să discutăm despre RSA (Rivest-Shamir-Adleman) "
                     "sau DSA (Digital Signature Algorithm)?"
            )

        return []    

class ActionCompareAsymmetricAlgorithm(Action):
    def name(self) -> Text:
        return "action_compare_asymmetric_algorithm"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        full_text = tracker.latest_message.get('text', '').lower().strip()
        normalized = full_text.replace(" ", "").replace("-", "")

        found_keys = []

        for key in RSA_KEY_ATTRIBUTES.keys():
            key_normalized = key.replace(" ", "").replace("-", "")
            if key_normalized in normalized and key not in found_keys:
                found_keys.append(key)

        if len(found_keys) >= 2:
            algorithms_data = [RSA_KEY_ATTRIBUTES[k] for k in found_keys]

            participants = ", ".join([d['name'] for d in algorithms_data[:-1]]) + " și " + algorithms_data[-1]['name']
            intro = f"Iată analiza comparativă între {participants}:\n"

            def join_attr(key):
                return " vs ".join([d[key].lower() for d in algorithms_data])

            key_points = (
                f"• Dimensiune cheie: {join_attr('key_size')}.\n"
                f"• Securitate: " + " vs ".join([f"{d['name']} ({d['security'].lower()})" for d in algorithms_data]) + ".\n"
                f"• Viteză: {join_attr('speed')}.\n"
            )

            if "rsa-4096" in found_keys:
                conclusion = "Concluzie: RSA-4096 oferă cel mai ridicat nivel de securitate, fiind recomandat pentru aplicații critice unde performanța nu este prioritară.\n"
            elif "rsa-2048" in found_keys and "rsa-1024" in found_keys:
                conclusion = "Concluzie: RSA-2048 reprezintă standardul actual recomandat, cheile de 1024 de biți fiind considerate depreciate și nesigure.\n"
            else:
                conclusion = "Concluzie: RSA-2048 reprezintă standardul actual recomandat, oferind un echilibru bun între securitate și performanță.\n"

            cta = "👉 Test practic: Poți vedea aceste diferențe de performanță chiar acum! Rulează un benchmark RSA în dashboard și observă graficul comparativ."

            dispatcher.utter_message(text=intro + key_points + conclusion + cta)

        elif len(found_keys) == 1:
            dispatcher.utter_message(
                text=f"Am identificat că vrei o comparație pentru {found_keys[0].upper()}, dar cu ce altă dimensiune de cheie dorești să o compar? (ex: RSA-1024, RSA-2048 sau RSA-4096)"
            )
        else:
            dispatcher.utter_message(
                text="Nu am identificat dimensiunile de cheie pentru comparație. "
                     "Te rog specifică cel puțin două variante (ex: RSA-1024, RSA-2048, RSA-4096)."
            )

        return []
    
class ActionCompareRsaDsa(Action):
    def name(self) -> Text:
        return "action_compare_rsa_dsa"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        full_text = tracker.latest_message.get('text', '').lower().strip()
        normalized = full_text.replace(" ", "").replace("-", "")

        found_keys = []

        for key in RSA_DSA_ATTRIBUTES.keys():
            if key in normalized and key not in found_keys:
                found_keys.append(key)

        if len(found_keys) == 2:
            algorithms_data = [RSA_DSA_ATTRIBUTES[k] for k in found_keys]

            participants = " și ".join([d['name'] for d in algorithms_data])
            intro = f"Iată analiza comparativă între {participants}:\n"

            key_points = (
                f"• Scop: " + " vs ".join([f"{d['name']} ({d['scope'].lower()})" for d in algorithms_data]) + ".\n"
                f"• Securitate: " + " vs ".join([f"{d['name']} ({d['security'].lower()})" for d in algorithms_data]) + ".\n"
                f"• Viteză: " + " vs ".join([f"{d['name']} ({d['speed'].lower()})" for d in algorithms_data]) + ".\n"
                f"• Utilizare: " + " vs ".join([f"{d['name']} ({d['usage'].lower()})" for d in algorithms_data]) + ".\n"
            )

            conclusion = (
                "Concluzie: RSA este mai versatil, fiind folosit atât pentru criptare cât și pentru semnături digitale, "
                "în timp ce DSA este specializat exclusiv pentru semnături digitale, oferind o viteză mai mare la semnare.\n"
            )

            cta = "👉 Test practic: Poți vedea diferențele de performanță chiar acum! Rulează un benchmark RSA în dashboard și observă graficul comparativ."

            dispatcher.utter_message(text=intro + key_points + conclusion + cta)

        else:
            dispatcher.utter_message(
                text="Vrei să compar algoritmii RSA (Rivest-Shamir-Adleman) și DSA (Digital Signature Algorithm)? "
                     "Specifică ambii algoritmi în mesajul tău."
            )

        return []
    
class ActionCalculateSymmetricMetrics(Action):
    def name(self) -> Text:
        return "action_calculate_symmetric_metrics"

    def run(self, dispatcher, tracker, domain) -> List[Dict[Text, Any]]:

        entities = [e.lower().strip() for e in tracker.get_latest_entity_values("crypto_concept")]
        full_text = tracker.latest_message.get('text', '').lower().strip()
        original_text = tracker.latest_message.get('text', '')

        match = re.search(r'[„"\'«»](.+?)[„"\'»\"«]', original_text)
        user_text = match.group(1) if match else None

        metadata = tracker.latest_message.get('metadata', {})
        file_content = metadata.get('file_content', None)
        user_text = file_content or user_text

        raw_input = (user_text if user_text else "CryptoDemo")[:500]
        sanitized_input = shlex.quote(raw_input)

        if "3des" in entities or "3des" in full_text:
            algo_display = "3DES"
        elif "des" in entities or "des" in full_text:
            algo_display = "DES"
        else:
            algo_display = "AES"

        mode_display = "ECB" if "ecb" in entities or "ecb" in full_text else "CBC"

        ip_address = os.getenv("SSH_HOST", "127.0.0.1")
        port = int(os.getenv("SSH_PORT", 2222))
        username = os.getenv("SSH_USER", "seed")
        password = os.getenv("SSH_PASS")
        script_path = "/home/seed/Desktop/symmetric_compare.py"

        if not password:
            dispatcher.utter_message(
                text="Se pare că am întâmpinat o mică problemă tehnică în conectarea la serverul de calcule.\n"
                     "Te rog să reîncerci peste câteva momente!"
            )
            return []

        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        try:
            client.connect(ip_address, port=port, username=username, password=password)

            command = f"python3 {script_path} {sanitized_input}"
            stdin, stdout, stderr = client.exec_command(command)

            output = stdout.read().decode()
            error = stderr.read().decode()

            if output:
                try:
                    data = json.loads(output)
                except json.JSONDecodeError:
                    dispatcher.utter_message(text="Serverul de calcul nu este disponibil momentan. Te rugăm să încerci mai târziu.")
                    return []

                if user_text:
                    response = f"Criptare {algo_display}-{mode_display} finalizată! Textul \"{user_text}\" a fost criptat. Rezultatul și metricile sunt afișate în dashboard."
                else:
                    response = (
                        f"Criptare {algo_display}-{mode_display} finalizată! Textul demonstrativ \"CryptoDemo\" a fost criptat. "
                        f"Rezultatul și metricile sunt afișate în dashboard.\n"
                        f"💡 Pentru un text propriu, încearcă: criptează \"textul tău\" cu AES / DES / 3DES."
                    )

                dispatcher.utter_message(text=response)
                dispatcher.utter_message(json_message={
                    "command": "open_crypto_dashboard",
                    "algorithm": algo_display,
                    "mode": mode_display,
                    "results": data.get('results', {}),
                    "input_text": data.get('input_text', raw_input)
                })

            if error:
                dispatcher.utter_message(
                    text="Operația criptografică nu a putut fi executată.\n"
                         "Te rugăm să încerci din nou."
                )

        except Exception as e:
            dispatcher.utter_message(text="A apărut o eroare neașteptată. Te rugăm să încerci din nou.")
        finally:
            client.close()

        return []
    
class ActionCalculateHashMetrics(Action):
    def name(self) -> str:
        return "action_calculate_hash_metrics"
    
    def run(self, dispatcher, tracker, domain):
        entities = [e.lower().strip() for e in tracker.get_latest_entity_values("crypto_concept")]
        full_text = tracker.latest_message.get('text', '').lower().strip()
        original_text = tracker.latest_message.get('text', '')

        match = re.search(r'[„"\'«»](.+?)[„"\'»\"«]', original_text)
        user_text = match.group(1) if match else None
        metadata = tracker.latest_message.get('metadata', {})
        file_content = metadata.get('file_content', None)
        user_text = file_content or user_text

        raw_input = (user_text if user_text else "CryptoDemo")[:500]
        sanitized_input = shlex.quote(raw_input)

        if "sha512" in entities or "sha512" in full_text:
            algo_display = "SHA512"
        elif "sha256" in entities or "sha256" in full_text:
            algo_display = "SHA256"
        elif "md5" in entities or "md5" in full_text:
            algo_display = "MD5"
        else:
            algo_display = "SHA256"

        ip_address = os.getenv("SSH_HOST", "127.0.0.1")
        port = int(os.getenv("SSH_PORT", 2222))
        username = os.getenv("SSH_USER", "seed")
        password = os.getenv("SSH_PASS")
        script_path = "/home/seed/Desktop/hash_compare.py"

        if not password:
            dispatcher.utter_message(
                text="Se pare că am întâmpinat o mică problemă tehnică în conectarea la serverul de calcule.\n"
                     "Te rog să reîncerci peste câteva momente!"
            )
            return []

        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        try:
            client.connect(ip_address, port=port, username=username, password=password)

            command = f"python3 {script_path} {sanitized_input}"
            stdin, stdout, stderr = client.exec_command(command)
            output = stdout.read().decode()
            error = stderr.read().decode()

            if output:
                try:
                    data = json.loads(output)
                except json.JSONDecodeError:
                    dispatcher.utter_message(text="Serverul de calcul nu este disponibil momentan. Te rugăm să încerci mai târziu.")
                    return []

                results = data.get('results', {})

                if user_text:
                    response = f"Hash {algo_display} calculat pentru textul \"{user_text}\". Rezultatul și comparația sunt afișate în dashboard."
                else:
                    response = (
                        f"Hash {algo_display} calculat pentru textul demonstrativ \"CryptoDemo\". "
                        f"Rezultatul și comparația sunt afișate în dashboard.\n"
                        f"💡 Pentru un text propriu, încearcă: calculează hash {algo_display} pentru \"textul tău\"."
                    )

                dispatcher.utter_message(text=response)
                dispatcher.utter_message(json_message={
                    "command": "open_hash_dashboard",
                    "algorithm": algo_display,
                    "results": results,
                    "input_text": data.get('input_text', raw_input)
                })

            if error:
                dispatcher.utter_message(
                    text="Operația criptografică nu a putut fi executată.\n"
                         "Te rugăm să încerci din nou."
                )

        except Exception as e:
            dispatcher.utter_message(text="A apărut o eroare neașteptată. Te rugăm să încerci din nou.")
        finally:
            client.close()

        return []


class ActionCalculateRsaMetrics(Action):
    def name(self) -> str:
        return "action_calculate_rsa_metrics"
    
    def run(self, dispatcher, tracker, domain):
        entities = [e.lower().strip() for e in tracker.get_latest_entity_values("crypto_concept")]
        full_text = tracker.latest_message.get('text', '').lower().strip()
        original_text = tracker.latest_message.get('text', '')

        match = re.search(r'[„"\'«»](.+?)[„"\'»\"«]', original_text)
        user_text = match.group(1) if match else None
        metadata = tracker.latest_message.get('metadata', {})
        file_content = metadata.get('file_content', None)
        user_text = file_content or user_text

        raw_input = (user_text if user_text else "CryptoDemo")[:500]
        sanitized_input = shlex.quote(raw_input)

        if "rsa-4096" in entities or "rsa-4096" in full_text:
            algo_display = "RSA-4096"
        elif "rsa-2048" in entities or "rsa-2048" in full_text:
            algo_display = "RSA-2048"
        elif "rsa-1024" in entities or "rsa-1024" in full_text:
            algo_display = "RSA-1024"
        else:
            algo_display = "RSA-4096"

        ip_address = os.getenv("SSH_HOST", "127.0.0.1")
        port = int(os.getenv("SSH_PORT", 2222))
        username = os.getenv("SSH_USER", "seed")
        password = os.getenv("SSH_PASS")
        script_path = "/home/seed/Desktop/rsa_compare.py"

        if not password:
            dispatcher.utter_message(
                text="Se pare că am întâmpinat o mică problemă tehnică în conectarea la serverul de calcule.\n"
                     "Te rog să reîncerci peste câteva momente!"
            )
            return []

        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        try:
            client.connect(ip_address, port=port, username=username, password=password)

            command = f"python3 {script_path} {sanitized_input}"
            stdin, stdout, stderr = client.exec_command(command)
            output = stdout.read().decode()
            error = stderr.read().decode()

            if output:
                try:
                    data = json.loads(output)
                except json.JSONDecodeError:
                    dispatcher.utter_message(text="Serverul de calcul nu este disponibil momentan. Te rugăm să încerci mai târziu.")
                    return []

                results = data.get('results', {})

                if user_text:
                    response = (
                        f"Criptare {algo_display} finalizată! Textul \"{user_text}\" a fost criptat. "
                        f"Rezultatul și metricile sunt afișate în dashboard."
                    )
                else:
                    response = (
                        f"Criptare {algo_display} finalizată! Textul demonstrativ \"CryptoDemo\" a fost criptat. "
                        f"Rezultatul și metricile sunt afișate în dashboard.\n"
                        f"💡 Pentru un text propriu, încearcă: criptează \"textul tău\" cu RSA-4096 / RSA-2048 / RSA-1024."
                    )

                dispatcher.utter_message(text=response)
                dispatcher.utter_message(json_message={
                    "command": "open_rsa_dashboard",
                    "algorithm": algo_display,
                    "results": results,
                    "input_text": data.get('input_text', raw_input)
                })

            if error:
                dispatcher.utter_message(
                    text="Operația criptografică nu a putut fi executată.\n"
                         "Te rugăm să încerci din nou."
                )

        except Exception as e:
            dispatcher.utter_message(text="A apărut o eroare neașteptată. Te rugăm să încerci din nou.")
        finally:
            client.close()

        return []