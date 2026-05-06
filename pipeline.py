from extract import extract_crypto
from transform import transform_crypto
from load import load_crypto

raw = extract_crypto()
clean = transform_crypto(raw)
load_crypto(clean)
print("✅ Pipeline ran successfully!")