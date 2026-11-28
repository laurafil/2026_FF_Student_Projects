import pandas as pd

# 1. File paths (update 'clarity_export.csv' to your actual filename)
INPUT_FILE = "Clarity_Export_Filonenkaitė_Laura_2026-11-28_065615.csv"
OUTPUT_FILE = "real_27-28.csv"

# Load the raw Dexcom Clarity CSV
df = pd.read_csv(INPUT_FILE)

# 2. Keep only rows with a valid timestamp (drops FirstName, Device, Alert metadata rows)
df = df[df["Timestamp (YYYY-MM-DDThh:mm:ss)"].notna()].copy()
df["timestamp"] = pd.to_datetime(df["Timestamp (YYYY-MM-DDThh:mm:ss)"])

# Round timestamps to the nearest hour (e.g., 08:04 -> 08:00, 07:56 -> 08:00)
# If you prefer flooring to the current hour (08:55 -> 08:00), change .round("h") to .floor("h")
df["hour_bucket"] = df["timestamp"].dt.round("h")

# 3. Process Glucose Readings (EGV)
egv = df[df["Event Type"] == "EGV"].copy()
egv["glucose_mmol"] = pd.to_numeric(egv["Glucose Value (mmol/L)"], errors="coerce")

# Convert mmol/L to mg/dL (1 mmol/L = 18.0182 mg/dL)
egv["glucose_mg_dl"] = (egv["glucose_mmol"] * 18.0182).round().astype("Int64")

# Pick the reading closest to the exact hour mark (or use .mean() for hourly average)
egv["dist_to_hour"] = (egv["timestamp"] - egv["hour_bucket"]).abs()
hourly_glucose = (
    egv.sort_values("dist_to_hour")
    .groupby("hour_bucket", as_index=False)
    .first()[["hour_bucket", "glucose_mg_dl"]]
)

# 4. Process Meal / Carb Events
# Dexcom logs meals under Event Type 'Carbs', 'Food', or 'Notes'
meal_mask = df["Event Type"].isin(["Carbs", "Food", "Meal", "Notes"])
meals = df[meal_mask].copy()


def extract_meal_text(row):
  # Check if Dexcom included text in Event Subtype or Patient Info
  for col in ["Event Subtype", "Patient Info"]:
    val = str(row.get(col, "")).strip()
    if val and val.lower() != "nan":
      return val
  # Fallback if Clarity only exported the carb gram number
  carbs = str(row.get("Carb Value (grams)", "")).strip()
  if carbs and carbs.lower() != "nan":
    return f"Carbs ({carbs}g)"
  return ""


def split_food_and_salad(entries):
  foods = []
  salads = []
  for entry in entries:
    if not entry:
      continue
    # Split comma-separated items if multiple items were logged in one note
    parts = [p.strip() for p in entry.split(",") if p.strip()]
    for part in parts:
      if "salad" in part.lower():
        salads.append(part)
      else:
        foods.append(part)
  return ", ".join(foods), ", ".join(salads)


if not meals.empty:
  meals["raw_text"] = meals.apply(extract_meal_text, axis=1)
  hourly_meals = (
      meals.groupby("hour_bucket")["raw_text"]
      .apply(lambda items: pd.Series(split_food_and_salad(items)))
      .unstack()
      .reset_index()
  )
  hourly_meals.columns = ["hour_bucket", "food", "salads"]
else:
  hourly_meals = pd.DataFrame(columns=["hour_bucket", "food", "salads"])

# 5. Merge Glucose & Meals and Format Output
result = pd.merge(hourly_glucose, hourly_meals, on="hour_bucket", how="outer")
result = result.sort_values("hour_bucket").reset_index(drop=True)

result["date"] = result["hour_bucket"].dt.strftime("%Y-%m-%d")
result["hour"] = result["hour_bucket"].dt.strftime("%H:%M")

# Reorder columns and replace NaN with empty strings for clean CSV output
final_df = result[["date", "hour", "glucose_mg_dl", "food", "salads"]].fillna(
    ""
)

final_df.to_csv(OUTPUT_FILE, index=False)
print(f"Saved {len(final_df)} rows to {OUTPUT_FILE}")
print(final_df.head(15).to_string(index=False))