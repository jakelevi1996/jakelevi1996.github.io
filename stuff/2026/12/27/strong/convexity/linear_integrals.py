from jutility import plotting

a = 2
b = 5

sp_kw = {
    "ylim": [-a-1, b+1],
    "xt":   [0, a, b],
    "xtl":  [0, "$a$", "$b$"],
    "yt":   [-a, 0, b-a, b],
    "ytl":  ["$-a$", 0, "$b-a$", "$b$"],
    "axis_equal": True,
}
fb_kw = {
    "c": "b",
    "a": 0.2,
}

mp = plotting.MultiPlot(
    plotting.Subplot(
        plotting.AxLine([0, -a], slope=1),
        plotting.FillBetween([a, b], [0, 0], [0, b-a], **fb_kw),
        plotting.HLine(0, c="k"),
        plotting.VLine(0, c="k"),
        **sp_kw,
        title="$y=x-a$",
    ),
    plotting.Subplot(
        plotting.AxLine([0, b], slope=-1),
        plotting.FillBetween([a, b], [0, 0], [b-a, 0], **fb_kw),
        plotting.HLine(0, c="k"),
        plotting.VLine(0, c="k"),
        **sp_kw,
        title="$y=b-x$",
    ),
    fs=[6.5, 2.5],
    ws=0.3,
)
plotting.set_latex_params()
mp.save(
    "linear_integrals",
    "stuff/2026/12/27/strong/convexity/",
    pdf=True,
)
