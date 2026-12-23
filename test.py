import altair as alt
import pandas as pd
from linter import check_truncated_bar, lie_factor

df = pd.DataFrame({"year": ["2024", "2025"], "sales": [50, 55]})

bad = alt.Chart(df).mark_bar(clip=True).encode(
    x="year",
    y=alt.Y("sales", scale=alt.Scale(domain=[45, 60])),
)
good = alt.Chart(df).mark_bar().encode(x="year", y="sales")

print("Bad:", check_truncated_bar(bad.to_dict()))
print("Good:", check_truncated_bar(good.to_dict()))
print("Lie factor:", lie_factor(50, 55, 45))
bad.save("bad.html")