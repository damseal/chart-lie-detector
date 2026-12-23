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

from linter import check_dual_axis

df2 = pd.DataFrame({"year": ["2023", "2024", "2025"],
                    "sales": [50, 52, 55],
                    "staff": [5, 9, 14]})
base = alt.Chart(df2).encode(x="year")
dual = alt.layer(
    base.mark_bar().encode(y="sales"),
    base.mark_line(color="red").encode(y="staff"),
).resolve_scale(y="independent")

print("Dual:", check_dual_axis(dual.to_dict()))
print("Single:", check_dual_axis(good.to_dict()))
dual.save("dual.html")


print("Layered bad:", check_truncated_bar(alt.layer(bad).to_dict()))
print("Layered good:", check_truncated_bar(dual.to_dict()))