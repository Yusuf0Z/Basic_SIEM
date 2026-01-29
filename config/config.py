import os
import yaml

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KuralDosyası = os.path.join(BASE_DIR, "rules.yaml")

def KuralYukle(KuralDosyası):
    with open(KuralDosyası, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f).get('rules', [])
    
#README.md için notlar:
# rules.yaml dosyamdaki veriyi, kurallarda matchleşen kelimeleri kontrol eder. 