def lie_factor(a, b, baseline=0):
    data_change = (b - a) / a
    visual_change = (b - a) / (a - baseline)
    return visual_change / data_change

def check_truncated_bar(spec):
    mark = spec.get("mark")
    mark = mark.get("type") if isinstance(mark, dict) else mark
    scale = spec.get("encoding", {}).get("y", {}).get("scale") or {}
    cut = scale.get("zero") is False or scale.get("domain", [0])[0] > 0
    if mark == "bar" and cut:
        return "Bar chart y-axis doesn't start at zero"