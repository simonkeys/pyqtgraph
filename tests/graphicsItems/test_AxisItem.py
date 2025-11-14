from math import isclose

import pytest

import pyqtgraph as pg

app = pg.mkQApp()

def test_AxisItem_left_ticks(monkeypatch):
    # Test positions and text of ticks in linear and log mode for a left side axis
    def test_left_linear_ticks(p, axisSpec, tickSpecs, textSpecs):
        # Tick y positions
        assert [round(t[-1].y(), 1) for t in tickSpecs] == [282.0, 199.1, 116.1, 33.2, 240.5, 157.6, 74.6, 273.7, 265.4, 257.1, 248.8, 232.2, 223.9, 215.6, 207.4, 190.8, 182.5, 174.2, 165.9, 149.3, 141.0, 132.7, 124.4, 107.8, 99.5, 91.2, 82.9, 66.4, 58.1, 49.8, 41.5, 24.9, 16.6, 8.3] 
        # Tick text
        assert [t[-1] for t in textSpecs] ==  ['-1', '0', '1', '2', '-0.5', '0.5', '1.5']

    def test_left_log_ticks(p, axisSpec, tickSpecs, textSpecs):
        # Tick y positions
        assert [round(t[-1].y(), 1) for t in tickSpecs] == [266.9, 252.5, 240.7, 230.8, 222.2, 214.6, 207.8, 163.1, 137.0, 118.4, 104.0, 92.3, 82.4, 73.8, 66.2, 59.4, 14.7]
        # Tick text
        assert [t[-1] for t in textSpecs] == ['0.4', '0.5', '0.6', '0.7', '0.8', '0.9', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10¹', '2·10¹']

    axis = pg.AxisItem('left')
    axis.setRange(-1, 2.4)
    win = pg.GraphicsLayoutWidget(size=(300, 300))
    win.addItem(axis)
    monkeypatch.setattr(axis, "drawPicture", test_left_linear_ticks)
    win.show()
    app.processEvents()
    axis.setLogMode(True)
    monkeypatch.setattr(axis, "drawPicture", test_left_log_ticks)
    axis.setRange(-.5, 1.4)
    app.processEvents()
    win.close()

def test_AxisItem_bottom_ticks(monkeypatch):
    # Test positions and text of ticks in linear and log mode for a bottom side axis
    def test_left_linear_ticks(p, axisSpec, tickSpecs, textSpecs):
        # Tick x positions
        assert [round(t[-1].x(), 1) for t in tickSpecs] == [0.0, 82.9, 165.9, 248.8, 41.5, 124.4, 207.4, 8.3, 16.6, 24.9, 33.2, 49.8, 58.1, 66.4, 74.6, 91.2, 99.5, 107.8, 116.1, 132.7, 141.0, 149.3, 157.6, 174.2, 182.5, 190.8, 199.1, 215.6, 223.9, 232.2, 240.5, 257.1, 265.4, 273.7, 282.0]
        # Tick text
        assert [t[-1] for t in textSpecs] == ['0', '1', '2', '-0.5', '0.5', '1.5']

    def test_left_log_ticks(p, axisSpec, tickSpecs, textSpecs):
        # Tick x positions
        assert [round(t[-1].x(), 1) for t in tickSpecs] == [0.0, 82.9, 165.9, 248.8, 25.0, 39.6, 49.9, 58.0, 64.5, 70.1, 74.9, 79.1, 82.9, 107.9, 122.5, 132.9, 140.9, 147.5, 153.0, 157.8, 162.1, 165.9, 190.9, 205.5, 215.8, 223.9, 230.4, 236.0, 240.8, 245.0, 248.8, 273.8]
        # Tick text
        assert [t[-1] for t in textSpecs] == ['1', '10¹', '10²']

    axis = pg.AxisItem('bottom')
    axis.setRange(-1, 2.4)
    win = pg.GraphicsLayoutWidget(size=(300, 300))
    win.addItem(axis)
    monkeypatch.setattr(axis, "drawPicture", test_left_linear_ticks)
    win.show()
    app.processEvents()
    axis.setLogMode(True)
    monkeypatch.setattr(axis, "drawPicture", test_left_log_ticks)
    app.processEvents()
    win.close()

def test_AxisItem_stopAxisAtTick(monkeypatch):
    def test_bottom(p, axisSpec, tickSpecs, textSpecs):
        viewPixelSize = view.viewPixelSize()
        assert isclose(view.mapToView(axisSpec[1]).x(), 0.25, abs_tol=viewPixelSize[0])
        assert isclose(view.mapToView(axisSpec[2]).x(), 0.75, abs_tol=viewPixelSize[0])

    def test_left(p, axisSpec, tickSpecs, textSpecs):
        viewPixelSize = view.viewPixelSize()
        assert isclose(view.mapToView(axisSpec[1]).y(), 0.875, abs_tol=viewPixelSize[1])
        assert isclose(view.mapToView(axisSpec[2]).y(), 0.125, abs_tol=viewPixelSize[1])

    plot = pg.PlotWidget()
    view = plot.plotItem.getViewBox()
    bottom = plot.getAxis("bottom")
    bottom.setRange(0, 1)
    bticks = [(0.25, "a"), (0.6, "b"), (0.75, "c")]
    bottom.setTicks([bticks, bticks])
    bottom.setStyle(stopAxisAtTick=(True, True))
    monkeypatch.setattr(bottom, "drawPicture", test_bottom)

    left = plot.getAxis("left")
    lticks = [(0.125, "a"), (0.55, "b"), (0.875, "c")]
    left.setTicks([lticks, lticks])
    left.setRange(0, 1)
    left.setStyle(stopAxisAtTick=(True, True))
    monkeypatch.setattr(left, "drawPicture", test_left)

    plot.show()
    app.processEvents()
    plot.close()


def test_AxisItem_viewUnlink():
    plot = pg.PlotWidget()
    view = plot.plotItem.getViewBox()
    axis = plot.getAxis("bottom")
    assert axis.linkedView() == view
    axis.unlinkFromView()
    assert axis.linkedView() is None


class FakeSignal:

    def __init__(self):
        self.calls = []

    def connect(self, *args, **kwargs):
        self.calls.append('connect')

    def disconnect(self, *args, **kwargs):
        self.calls.append('disconnect')


class FakeView:

    def __init__(self):
        self.sigYRangeChanged = FakeSignal()
        self.sigXRangeChanged = FakeSignal()
        self.sigResized = FakeSignal()


def test_AxisItem_bottomRelink():
    axis = pg.AxisItem('bottom')
    fake_view = FakeView()
    axis.linkToView(fake_view)
    assert axis.linkedView() == fake_view
    assert fake_view.sigYRangeChanged.calls == []
    assert fake_view.sigXRangeChanged.calls == ['connect']
    assert fake_view.sigResized.calls == ['connect']
    axis.unlinkFromView()
    assert fake_view.sigYRangeChanged.calls == []
    assert fake_view.sigXRangeChanged.calls == ['connect', 'disconnect']
    assert fake_view.sigResized.calls == ['connect', 'disconnect']


def test_AxisItem_leftRelink():
    axis = pg.AxisItem('left')
    fake_view = FakeView()
    axis.linkToView(fake_view)
    assert axis.linkedView() == fake_view
    assert fake_view.sigYRangeChanged.calls == ['connect']
    assert fake_view.sigXRangeChanged.calls == []
    assert fake_view.sigResized.calls == ['connect']
    axis.unlinkFromView()
    assert fake_view.sigYRangeChanged.calls == ['connect', 'disconnect']
    assert fake_view.sigXRangeChanged.calls == []
    assert fake_view.sigResized.calls == ['connect', 'disconnect']


def test_AxisItem_conditionalSIPrefix():
    plot = pg.PlotWidget()
    plot.setLabel("bottom", "Time", units="s", siPrefix=True, siPrefixEnableRanges=((1, 1e6),))
    bottom = plot.getAxis("bottom")
    bottom.setRange(0, 1e6)
    assert "Time (Ms)" in bottom.labelString()
    bottom.setRange(0, 1e3)
    assert "Time (ks)" in bottom.labelString()
    bottom.setRange(0, 1e9)
    assert "Time (s)" in bottom.labelString()
    bottom.setRange(0, 1e-9)
    assert "Time (s)" in bottom.labelString()
    bottom.setRange(-1e-9, 0)
    assert "Time (s)" in bottom.labelString()
    bottom.setRange(-1e3, 0)
    assert "Time (ks)" in bottom.labelString()
    bottom.setRange(-1e9, 0)
    assert "Time (s)" in bottom.labelString()


def test_AxisItem_tickFont(monkeypatch):
    def collides(textSpecs):
        fontMetrics = pg.Qt.QtGui.QFontMetrics(font)
        for rect, _, text in textSpecs:
            br = fontMetrics.tightBoundingRect(text)
            if rect.height() < br.height() or rect.width() < br.width():
                return True
        return False

    def test_collision(p, axisSpec, tickSpecs, textSpecs):
        assert not collides(textSpecs)

    plot = pg.PlotWidget()
    bottom = plot.getAxis("bottom")
    left = plot.getAxis("left")
    font = bottom.linkedView().font()
    font.setPointSize(25)
    bottom.setStyle(tickFont=font)
    left.setStyle(tickFont=font)
    monkeypatch.setattr(bottom, "drawPicture", test_collision)
    monkeypatch.setattr(left, "drawPicture", test_collision)

    plot.show()
    app.processEvents()
    plot.close()


@pytest.mark.parametrize('orientation,label_kwargs,labelText,labelUnits', [
    ('left', {}, '', '',),
    ('left', dict(text='Position', units='mm'), 'Position', 'mm'),
    ('left', dict(text=None, units=None), '', ''),
    ('left', dict(text='Current', units=None), 'Current', ''),
    ('left', dict(text='', units='V'), '', 'V')
])
def test_AxisItem_label_visibility(orientation, label_kwargs, labelText: str, labelUnits: str):
    """Test the visibility of the axis item using `setLabel`"""
    axis = pg.AxisItem(orientation)
    axis.setLabel(**label_kwargs)
    assert axis.labelText == labelText
    assert axis.labelUnits == labelUnits
    assert (
        axis.label.isVisible() 
        if any(label_kwargs.values())
        else not axis.label.isVisible()
    )

@pytest.mark.parametrize(
    "orientation,x,y,expected",
    [
       ('top', False, True, False),
       ('top', True, False, True),
       ('left', False, True, True),
       ('left', True, False, False),
    ],
)
def test_AxisItem_setLogMode_two_args(orientation, x, y, expected):
    axis = pg.AxisItem(orientation)
    axis.setLogMode(x, y)
    assert axis.logMode == expected

@pytest.mark.parametrize(
    "orientation,log,expected",
    [
       ('top', True, True),
       ('left', True, True),
       ('top', False, False),
       ('left', False, False),
    ],
)
def test_AxisItem_setLogMode_one_arg(orientation, log, expected):
    axis = pg.AxisItem(orientation)
    axis.setLogMode(log)
    assert axis.logMode == expected
