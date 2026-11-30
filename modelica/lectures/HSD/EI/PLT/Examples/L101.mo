within lectures.HSD.EI.PLT.Examples;
model L101 "Behälter L101 mit Ablauf über das Handventil HV102 ins Freie: der Zulauf FZU101 als Massenstrom (Eingang), Zu- und Ablauf am Boden; der Ablauf allein durch die Schwerkraft, proportional zur Wurzel des Füllstands; Füllstand und Ablauf gemessen"
  inner Modelica.Fluid.System system "Schwerkraft, Umgebung: für Modelica.Fluid" annotation(Placement(transformation(origin = {-100, 66}, extent = {{-4, -4}, {4, 4}})));
  Fabelica.Process.Net.FlowBoundary feed(Enthalpy = 83.68, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Zulauf: Wasser, 20 degC, sein Massenstrom FZU101" annotation(Placement(transformation(origin = {-70, 3}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Vessels.StorageTank tank(Volume = 2, ShellLength = 2, NumberOfPorts = 2, PortHeights = {0, 0}, LevelStart = 50, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Behälter: 2 m hoch, Querschnitt 1 m2; Zu- und Ablauf am Boden" annotation(Placement(transformation(origin = {-20, 21}, extent = {{-20, -20}, {20, 20}})));
  Fabelica.Process.Measurements.LevelIndicator lt101 "Füllstand in m" annotation(Placement(transformation(origin = {12, 13}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Measurements.MeasuringPoint fm102(redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Messstelle im Ablauf" annotation(Placement(transformation(origin = {40, -30}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Measurements.FlowIndicator fi102 "Ablauf in kg/s" annotation(Placement(transformation(origin = {40, -5}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Valves.Valve hv102(Kvs = 40, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Handventil im Ablauf, lineare Kennlinie" annotation(Placement(transformation(origin = {70, -30}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Net.PressureBoundary sink(Pressure = 1, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Ablauf ins Freie, 1 bar" annotation(Placement(transformation(origin = {105, -30}, extent = {{10, -10}, {-10, 10}})));
  Fabelica.Process.Net.NetMedium water(redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Wasser" annotation(Placement(transformation(origin = {90, -18}, extent = {{-6, -6}, {6, 6}})));
  Fabelica.Interfaces.RealInput FZU101(start = 2.727, min = 0, max = 6) "Zulauf in kg/s" annotation(Placement(transformation(origin = {-95, 3}, extent = {{-2, -2}, {2, 2}})));
  Fabelica.Interfaces.RealInput HV102_Y(start = 80, min = 0, max = 100) "Stellung des Ablaufventils in %" annotation(Placement(transformation(origin = {70, -12}, extent = {{-2, -2}, {2, 2}}, rotation = -90)));
  Fabelica.Interfaces.RealOutput LI101_PV "Füllstand in m" annotation(Placement(transformation(origin = {31, 17}, extent = {{-2, -2}, {2, 2}})));
  Fabelica.Interfaces.RealOutput FI102_PV "Ablauf in kg/s" annotation(Placement(transformation(origin = {59, -1}, extent = {{-2, -2}, {2, 2}})));
equation
  connect(FZU101, feed.MassFlow) annotation(Line(points = {{-95, 3}, {-81, 3}}, color = {37, 99, 235}), __fabelica(analysis = "in"));
  connect(feed.A, tank.N[1]) annotation(Line(points = {{-60, 3}, {-38, 3}}, color = {168, 123, 0}, thickness = 1));
  connect(tank.N[2], fm102.A) annotation(Line(points = {{-38, 3}, {-38, -30}, {30, -30}}, color = {168, 123, 0}, thickness = 1));
  connect(fm102.B, hv102.A) annotation(Line(points = {{50, -30}, {60, -30}}, color = {168, 123, 0}, thickness = 1));
  connect(hv102.B, sink.A) annotation(Line(points = {{80, -30}, {95, -30}}, color = {168, 123, 0}, thickness = 1));
  connect(water.A, sink.A) annotation(Line(points = {{90, -24}, {90, -30}, {95, -30}}, color = {168, 123, 0}, thickness = 1));
  connect(tank.M[1], lt101.Measure) annotation(Line(points = {{-2, 3}, {12, 3}}, color = {37, 99, 235}));
  connect(lt101.PV, LI101_PV) annotation(Line(points = {{23, 17}, {31, 17}}, color = {37, 99, 235}), __fabelica(analysis = "out"));
  connect(fm102.Measure, fi102.Measure) annotation(Line(points = {{40, -26}, {40, -15}}, color = {37, 99, 235}));
  connect(fi102.PV, FI102_PV) annotation(Line(points = {{51, -1}, {59, -1}}, color = {37, 99, 235}));
  connect(HV102_Y, hv102.Position) annotation(Line(points = {{70, -12}, {70, -22}}, color = {37, 99, 235}));
  annotation(experiment(StopTime = 3600, Interval = 1));
end L101;
