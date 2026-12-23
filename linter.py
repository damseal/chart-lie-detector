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

def check_dual_axis(spec):
    independent = spec.get("resolve", {}).get("scale", {}).get("y") == "independent"
    y_layers = [l for l in spec.get("layer", []) if "y" in l.get("encoding", {})]
    if independent and len(y_layers) > 1:
        return "Dual y-axes can suggest a false relationship"