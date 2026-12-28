import torch
import juml
from jutility import plotting, util, cli

def y(x: torch.Tensor) -> torch.Tensor:
    return a4*x**4/24 + a3*x**3/6 + a2*x**2/2 + a1*x + a0

def dy(x: torch.Tensor) -> torch.Tensor:
    return a4*x**3/6 + a3*x**2/2 + a2*x + a1

def ddy(x: torch.Tensor) -> torch.Tensor:
    return a4*x**2/2 + a3*x + a2

a       = 2
b       = 9
mx      = 5
ca      = 10
m       = 2
alpha   = 0.8
ga      = -15
ya      = 0
n       = 200

a4 = 2*(ca - m)/((a - mx)**2)
a3 = -a4*mx
a2 = ca + a4*a*(2*mx - a)/2
a1 = ga - (a4*a**3/6 + a3*a**2/2 + a2*a)
a0 = ya - (a4*a**4/24 + a3*a**3/6 + a2*a**2/2 + a1*a)

z = a + alpha*(b - a)
x = torch.linspace(a, b, n)
x_az = torch.linspace(a, z, n)
x_zb = torch.linspace(z, b, n)
zero = torch.zeros(n)

yx = y(x)
ya = y(a)
yz = y(z)
yb = y(b)
dyx = dy(x)
dya = dy(a)
dyz = dy(z)
dyb = dy(b)
ddyx = ddy(x)
y_az = y(x_az)
y_zb = y(x_zb)
dy_az = dy(x_az)
dy_zb = dy(x_zb)

m = ddy(torch.tensor(mx).clip(a, b))

q   = (ya*(b - x) + yb*(x - a))/(b - a) - m*(b - x)*(x - a)/2
qz  = (ya*(b - z) + yb*(z - a))/(b - a) - m*(b - z)*(z - a)/2
dqz = (yb - ya)/(b - a) - m*(a + b)/2 + m*z

g_zb = yb - dy_zb*(b - x_zb) - m*(b - x_zb)**2/2
r_az = ya + dy_az*(x_az - a) - m*(x_az - a)**2/2

dg1_zb = dyb - m*(b - x_zb)
dr1_az = dya + m*(x_az - a)
dg2_zb = (yb - y_zb)/(b - x_zb) - m*(b - x_zb)/2
dr2_az = (y_az - ya)/(x_az - a) + m*(x_az - a)/2

dg2z = (yb - yz)/(b - z) - m*(b - z)/2
dr2z = (yz - ya)/(z - a) + m*(z - a)/2

B, R, G, P, C, O = plotting.ColourPicker.contrast()

mp = plotting.MultiPlot(
    plotting.Subplot(
        plotting.Line(x, yx, c=B, lw=3, z=80),
        plotting.Line(x, q,  c=C, lw=3, z=70),
        plotting.Line(x_zb, g_zb, c=G, lw=3, z=60),
        plotting.Line(x_az, r_az, c=R, lw=3, z=60),
        plotting.Line([z, z], [qz, yz], c=C, lw=3, z=90, m="o"),
        plotting.FillBetween(x_zb, g_zb, y_zb, c=G, a=0.2),
        plotting.FillBetween(x_az, r_az, y_az, c=R, a=0.2),
        xt=[a, z, b],
        xtl="$a$ $z$ $b$".split(),
        yt=[ya, yz, yb],
        ytl="$f(a)$ $f(z)$ $f(b)$".split(),
        xlim=[a, b],
        ylim=juml.util.expand_range(yx, 0.2),
        title="$f(x)$"
    ),
    plotting.Subplot(
        plotting.Line(x, dyx, c=B, lw=3, z=80),
        plotting.Line([z, z, z], [dg2z, dqz, dr2z], c=C, lw=3, z=90, m="o"),
        plotting.FillBetween(x_zb, dg1_zb, dg2_zb, c=G, a=0.2),
        plotting.FillBetween(x_az, dr1_az, dr2_az, c=R, a=0.2),
        plotting.AxLine([a, dya], slope=m, c=R, lw=3, z=50),
        plotting.AxLine([b, dyb], slope=m, c=G, lw=3, z=50),
        plotting.AxLine([z, dqz], slope=m, c=C, lw=3, z=50),
        xt=[a, z, b],
        xtl="$a$ $z$ $b$".split(),
        yt=[dya, dyz, dyb, 0],
        ytl="$f^{\\prime}(a)$ $f^{\\prime}(z)$ $f^{\\prime}(b)$ $0$".split(),
        xlim=[a, b],
        ylim=juml.util.expand_range(dyx, 0.2),
        title="$f^{\\prime}(x)$"
    ),
    plotting.Subplot(
        plotting.Line(x, ddyx, c=B, lw=3, z=50),
        plotting.HLine(m, c=C, lw=3, z=40),
        xt=[a, z, b],
        xtl="$a$ $z$ $b$".split(),
        yt=[0, m],
        ytl="$0$ $m$".split(),
        xlim=[a, b],
        ylim=[0, None],
        title="$f^{\\prime\\prime}(x)$"
    ),
    nr=1,
    fs=[10, 3],
)
mp.save(
    "quartic_bounds",
    "doc/2026_12_26_dpc_prelims/img",
)
