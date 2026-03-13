# 📊 Plotly Visualization Guide

## Cell-by-Cell Explanation for VR Training Centre Analysis

This guide explains all Plotly visualizations in the notebook, assuming Python familiarity but new to Plotly.

---

## 🔧 Imports & Core Concepts (Cell 3)

```python
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
```

| Module | Purpose | When to Use |
|--------|---------|-------------|
| `plotly.express` (px) | High-level API, quick charts | 80% of use cases — one-liners with DataFrames |
| `plotly.graph_objects` (go) | Low-level API, full control | Custom layouts, complex multi-trace figures |
| `make_subplots` | Multi-panel figures | Grids of charts, dual y-axes |

---

## 📌 Cell 6 — KPI Dashboard with `go.Indicator`

```python
fig.add_trace(go.Indicator(
    mode="number",
    value=value,
    title={"text": f"<b>{label}</b>", "font": {"size": 14}},
    number={"prefix": "₹", "valueformat": ",.0f", "font": {...}},
    domain={"row": 0, "column": i}
))

fig.update_layout(
    grid={"rows": 1, "columns": 4, "pattern": "independent"},
    ...
)
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `go.Indicator` | Displays single KPI values (dashboard tiles) |
| `mode="number"` | Shows just the number. Other modes: `"gauge"`, `"delta"`, `"number+delta"` |
| `domain` | Positions indicator in a grid (row/column based) |
| `valueformat` | D3 format string: `",.0f"` = comma-separated, zero decimals |
| `grid` in layout | Defines the overall grid structure |

---

## 📊 Cell 7 — Bar Chart with `px.bar`

```python
fig = px.bar(
    fin_df, x="Category", y="Amount", color="Type",
    color_discrete_map={"Income": "#00c9a7", "Cost": "#fc5c65", "Profit": "#45aaf2"},
    text_auto=".2s",
    template="plotly_white"
)
fig.update_layout(yaxis_tickprefix="₹", height=420)
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `color` | Column to color bars by; auto-generates legend |
| `color_discrete_map` | Explicit color mapping (overrides defaults) |
| `text_auto=".2s"` | Adds labels on bars; `.2s` = SI notation (5M, 1.5Cr) |
| `template` | Prebuilt themes: `"plotly_white"`, `"plotly_dark"`, `"ggplot2"`, `"seaborn"` |
| `update_layout()` | Modifies figure properties after creation |
| `yaxis_tickprefix` | Adds prefix (₹) to y-axis tick labels |

---

## 🥧 Cell 11 — Pie/Donut Chart

```python
fig = px.pie(sector_count, names="Sector", values="Count",
             hole=0.4, template="plotly_white")
fig.update_traces(textinfo="percent+label")
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `names` | Column for slice labels |
| `values` | Column for slice sizes |
| `hole=0.4` | Makes it a donut chart (40% hole in center). `0` = full pie |
| `textinfo` | What to show on slices: `"percent"`, `"label"`, `"value"`, or combinations |

---

## 📈 Cell 12 — Histogram with Overlay

```python
fig = px.histogram(df, x="skill_improvement_score", nbins=40,
                   color="industry_sector", barmode="overlay", opacity=0.7)
fig.add_vline(x=df["skill_improvement_score"].mean(), line_dash="dash",
              annotation_text=f"Mean={...}", annotation_position="top right")
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `nbins` | Number of histogram bins |
| `barmode` | `"overlay"` = transparent stacking, `"stack"` = stacked, `"group"` = side-by-side |
| `opacity` | Transparency (0-1) |
| `add_vline()` | Adds vertical reference line |
| `add_hline()` | Adds horizontal reference line |
| `add_vrect()` / `add_hrect()` | Adds shaded rectangular regions |

---

## 📊 Cell 13 — Bar Chart with Error Bars

```python
fig = px.bar(comp_by_sector, x="Sector", y="Mean_Completion",
             error_y="Std", text="Mean_Completion")
fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
fig.update_layout(yaxis_range=[70, 100])
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `error_y` | Column for error bar values (standard deviation, CI, etc.) |
| `text` | Column to use for bar labels |
| `texttemplate` | Custom format: `%{text:.1f}%` = 1 decimal + % sign |
| `textposition` | Label position: `"inside"`, `"outside"`, `"auto"` |
| `yaxis_range` | Fix axis range to `[min, max]` |

---

## 📦 Cell 14 — Box Plot

```python
fig = px.box(df, x="industry_sector", y="feedback_rating",
             color="industry_sector", points="outliers")
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `points` | Which points to show: `"outliers"`, `"all"`, `"suspectedoutliers"`, `False` |
| Box shows | Median, Q1/Q3 (box), whiskers (1.5×IQR), outliers |

---

## 🔵 Cell 15 — Scatter Plot with OLS Trendline

```python
fig = px.scatter(df, x="training_hours", y="skill_improvement_score",
                 color="industry_sector", opacity=0.6,
                 trendline="ols")
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `trendline="ols"` | Adds Ordinary Least Squares regression line (per color group) |
| `trendline="lowess"` | Local regression — smoother, captures non-linear patterns |
| `opacity` | Point transparency |
| `size` | Column for point sizes (bubble chart) |

---

## 🔵 Cell 16 — Scatter with LOWESS Trendline

```python
fig = px.scatter(df, x="system_reliability", y="completion_rate",
                 trendline="lowess")
```

### OLS vs LOWESS:

| Trendline | Best For |
|-----------|----------|
| `ols` | Linear relationships |
| `lowess` | Non-linear, curved relationships |

---

## 🌡️ Cell 17 — Correlation Heatmap

```python
fig = px.imshow(corr, text_auto=True, color_continuous_scale="RdBu_r")
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `px.imshow` | Displays 2D array/DataFrame as heatmap |
| `text_auto=True` | Annotates cells with values |
| `color_continuous_scale` | Color palette: `"RdBu_r"`, `"Viridis"`, `"Plasma"`, `"Blues"` |

### Common Color Scales:

| Scale | Use Case |
|-------|----------|
| `"RdBu_r"` | Diverging (correlation matrices) |
| `"Viridis"` | Sequential (universal) |
| `"Reds"` | Sequential (heat/intensity) |
| `"Greens"` | Sequential (positive metrics) |

---

## 🕸️ Cell 21 — Radar/Spider Chart

```python
fig.add_trace(go.Scatterpolar(
    r=vals,                                      # radius values
    theta=labels_display + [labels_display[0]],  # axis labels (close polygon)
    fill="toself",
    name=row["industry_sector"]
))

fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100])))
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `go.Scatterpolar` | Creates radar/spider chart trace |
| `r` | Radius values (one per axis) |
| `theta` | Axis labels |
| `fill="toself"` | Fills the polygon formed by the trace |
| **Close the polygon** | Append first value at end: `vals += [vals[0]]` |
| `polar.radialaxis.range` | Axis scale (e.g., 0-100) |

---

## 🫧 Cell 24 — Bubble Chart

```python
fig = px.scatter(bubble, x="Avg_Feedback", y="Avg_Skill",
                 size="Avg_Completion", color="industry_sector",
                 text="industry_sector", size_max=60)
fig.update_traces(textposition="top center")
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `size` | Column controlling bubble size |
| `size_max` | Cap on maximum bubble radius (pixels) |
| `text` | Column for point labels |
| `textposition` | Label position: `"top center"`, `"bottom right"`, etc. |

---

## 📊 Cell 27 — Dual Y-Axis Chart

```python
fig = make_subplots(specs=[[{"secondary_y": True}]])

fig.add_trace(go.Bar(x=..., y=..., name="Annual Profit"),
              secondary_y=False)

fig.add_trace(go.Scatter(x=..., y=..., name="Cumulative Net",
                          mode="lines+markers"),
              secondary_y=True)

fig.add_hline(y=0, line_dash="dash", secondary_y=True)

fig.update_yaxes(title_text="Annual Profit (₹)", secondary_y=False)
fig.update_yaxes(title_text="Cumulative Net (₹)", secondary_y=True)
```

### Key Concepts:

| Property | Explanation |
|----------|-------------|
| `make_subplots(specs=[[{"secondary_y": True}]])` | Enables second y-axis |
| `secondary_y=False` | Plot on left y-axis |
| `secondary_y=True` | Plot on right y-axis |
| `go.Bar` | Bar chart trace |
| `go.Scatter` | Line/scatter trace |
| `mode="lines+markers"` | Show both line and points |
| `add_hline(y=0)` | Horizontal reference line (break-even) |

---

## 🎯 Essential Plotly Patterns

### The Update Pattern

```python
# Create figure
fig = px.bar(df, x="col", y="val")

# Modify layout (titles, axes, margins)
fig.update_layout(title="My Chart", height=400)

# Modify traces (colors, markers, text)
fig.update_traces(marker_color="blue", textposition="outside")

# Add annotations
fig.add_vline(x=50, line_dash="dash")
fig.add_annotation(x=50, y=100, text="Important!")

# Display
fig.show()
```

### px vs go Decision Tree

```
Need a quick chart from DataFrame?
  └─ YES → Use px.bar(), px.scatter(), px.histogram(), etc.
  └─ NO → Need full control?
           └─ YES → Use go.Figure() + go.Bar(), go.Scatter(), etc.
```

### Common Parameters Cheat Sheet

| Parameter | Works With | Values |
|-----------|------------|--------|
| `color` | Most px charts | Column name |
| `template` | All charts | `"plotly_white"`, `"plotly_dark"`, `"ggplot2"` |
| `height` / `width` | `update_layout()` | Pixels (e.g., 400) |
| `title` | `update_layout()` | String or dict with font settings |
| `opacity` | Scatter, histogram | 0.0 - 1.0 |
| `barmode` | Bar, histogram | `"group"`, `"stack"`, `"overlay"` |

---

## 🔗 Useful Resources

- [Plotly Express Docs](https://plotly.com/python/plotly-express/)
- [Graph Objects Reference](https://plotly.com/python/graph-objects/)
- [Color Scales](https://plotly.com/python/builtin-colorscales/)
- [Templates](https://plotly.com/python/templates/)
