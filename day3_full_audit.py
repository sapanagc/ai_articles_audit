import pandas as pd

df = pd.read_csv("ai_articles_large.csv")

# 1. Shape
print("Shape:", df.shape)

# 2. Missing values
print("\nMissing values:")
print(df.isnull().sum())

# 3. Duplicates
print("\nDuplicate article_ids:", df.duplicated(subset=["article_id"]).sum())

# 4. License type breakdown
print("\nLicense type counts:")
print(df["license_type"].value_counts())

# 5. Rows with missing license_type
missing_license = df[df["license_type"].isnull()]
print(f"\nMissing license_type: {len(missing_license)} rows")
print(missing_license[["article_id", "title", "license_type"]])

# 6. Low word count articles
low_words = df[df["word_count"] < 500]
print(f"\nLow word count articles: {len(low_words)} rows")
print(low_words[["article_id", "title", "word_count"]])

# 7. Average word count by topic
print("\nAverage word count by topic:")
print(df.groupby("topic")["word_count"].mean().sort_values(ascending=False))

# 8. Tag each row and export
def find_issues(row):
    issues = []
    if pd.isnull(row["license_type"]):
        issues.append("missing license")
    if pd.isnull(row["author"]):
        issues.append("missing author")
    if row["word_count"] < 500:
        issues.append("low word count")
    return ", ".join(issues) if issues else "none"

df["audit_issues"] = df.apply(find_issues, axis=1)
df["audit_status"] = df["audit_issues"].apply(
    lambda x: "FAIL" if x != "none" else "PASS"
)

df.to_csv("audit_report_large.csv", index=False)
print("\n✅ Audit complete! Report saved to audit_report_large.csv")
print(df["audit_status"].value_counts())