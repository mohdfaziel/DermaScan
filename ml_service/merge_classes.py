import os
import shutil

SRC = "../dataset_clean"   # contains train/ and test/
DST = "../dataset_merged"  # output merged dataset

mapping = {
    "Acne and Rosacea Photos": "acne_rosacea",
    "Actinic Keratosis Basal Cell Carcinoma and other Malignant Lesions": "cancer_malignant",
    "Melanoma Skin Cancer Nevi and Moles": "cancer_malignant",

    "Atopic Dermatitis Photos": "dermatitis",
    "Eczema Photos": "dermatitis",
    "Poison Ivy Photos and other Contact Dermatitis": "dermatitis",

    "Cellulitis Impetigo and other Bacterial Infections": "infections_bacterial",

    "Herpes HPV and other STDs Photos": "infections_viral",
    "Warts Molluscum and other Viral Infections": "infections_viral",

    "Tinea Ringworm Candidiasis and other Fungal Infections": "fungal",

    "Psoriasis pictures Lichen Planus and related diseases": "psoriasis_lichen",

    "Scabies Lyme Disease and other Infestations and Bites": "infestation_bites",

    "Light Diseases and Disorders of Pigmentation": "pigmentation",

    "Hair Loss Photos Alopecia and other Hair Diseases": "hair_diseases",

    "Nail Fungus and other Nail Disease": "nail_diseases",

    "Seborrheic Keratoses and other Benign Tumors": "tumors_benign",

    "Vascular Tumors": "vascular",
    "Vasculitis Photos": "vascular",

    "Urticaria Hives": "urticaria",

    "Lupus and other Connective Tissue diseases": "systemic",
    "Systemic Disease": "systemic",

    "Bullous Disease Photos": "bullous",
    "Exanthems and Drug Eruptions": "drug_reaction"
}


splits = ["train", "test"]

# Create destination structure
for split in splits:
    for new_cls in set(mapping.values()):
        os.makedirs(os.path.join(DST, split, new_cls), exist_ok=True)

# Process train and test
for split in splits:
    split_src = os.path.join(SRC, split)
    split_dst = os.path.join(DST, split)

    print(f"Processing split: {split}")

    for old_cls in os.listdir(split_src):
        old_path = os.path.join(split_src, old_cls)

        if old_cls not in mapping:
            print(f"⚠ Skipping unmapped class: {old_cls}")
            continue

        new_cls = mapping[old_cls]
        new_path = os.path.join(split_dst, new_cls)

        os.makedirs(new_path, exist_ok=True)

        for img in os.listdir(old_path):
            shutil.copy(
                os.path.join(old_path, img),
                os.path.join(new_path, img)
            )

print("✔ Merging Complete!")
