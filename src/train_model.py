from src.data_generator import generate_dataset
from src.modeling import train_and_evaluate

if __name__ == "__main__":
    df = generate_dataset(seed=42, days=84)
    _, metrics, _ = train_and_evaluate(df)
    print("Training and chronological holdout evaluation complete.")
    for k,v in metrics.items():
        print(f"{k}: {v}")
