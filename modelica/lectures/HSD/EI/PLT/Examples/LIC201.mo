within lectures.HSD.EI.PLT.Examples;
model LIC201 "Füllstandsstrecke LIC201 (Praktikum: Modellprädiktive Regelung auf der SPS): Behälter T201 mit Zulaufventil V201 und Ablaufventil V202, ohne Regler; zum Kennenlernen und Linearisieren (Analysepunkte an der Ventilstellung und am Füllstand)"
  inner Modelica.Fluid.System system "Schwerkraft, Umgebung: für Modelica.Fluid" annotation(Placement(transformation(origin = {-125, -95}, extent = {{-4, -4}, {4, 4}})));
  Fabelica.Process.Net.NetMedium water(redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Wasser" annotation(Placement(transformation(origin = {110, -70}, extent = {{-6, -6}, {6, 6}})));
  Fabelica.Process.Net.PressureBoundary feed(Pressure = 3, Temperature = 20, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Zulauf, 3 bar" annotation(Placement(transformation(origin = {-110, -60}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Valves.ControlValve v201(Kvs = 20, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Zulaufventil V201, Stellglied von LIC201" annotation(Placement(transformation(origin = {-80, -60}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Vessels.StorageTank t201(Volume = 2, ShellLength = 2, NumberOfPorts = 2, PortHeights = {1.5, 0}, LevelStart = 50, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Behälter T201: 2 m hoch, 1 m2 Grundfläche, offen; Zulauf in 1,5 m Höhe, Ablauf am Boden; Start bei 1 m" annotation(Placement(transformation(origin = {-30, -70}, extent = {{-20, -20}, {20, 20}})));
  Fabelica.Process.Measurements.LevelIndicator lt201 "Füllstand in m" annotation(Placement(transformation(origin = {20, -70}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Valves.ControlValve v202(Kvs = 20, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Ablaufventil V202: seine Stellung ist die Störgröße" annotation(Placement(transformation(origin = {40, -100}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Net.PressureBoundary sink(Pressure = 1, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Ablauf in die Umgebung, 1 bar" annotation(Placement(transformation(origin = {80, -100}, extent = {{10, -10}, {-10, 10}})));
  Fabelica.Interfaces.RealInput V201_Y(start = 13, min = 0, max = 100) "Stellung des Zulaufventils V201 in %" annotation(Placement(transformation(origin = {-80, -30}, extent = {{-2, -2}, {2, 2}}, rotation = -90)));
  Fabelica.Interfaces.RealInput V202_Y(start = 50, min = 0, max = 100) "Stellung des Ablaufventils V202 in % (Störgröße)" annotation(Placement(transformation(origin = {40, -78}, extent = {{-2, -2}, {2, 2}}, rotation = -90)));
  Fabelica.Interfaces.RealOutput LT201_PV "Füllstand in m" annotation(Placement(transformation(origin = {60, -66}, extent = {{-2, -2}, {2, 2}})));
equation
  connect(feed.A, v201.A) annotation(Line(points = {{-100, -60}, {-90, -60}}, color = {168, 123, 0}, thickness = 1));
  connect(v201.B, t201.N[1]) annotation(Line(points = {{-70, -60}, {-50, -60}, {-50, -61}, {-48, -61}}, color = {168, 123, 0}, thickness = 1));
  connect(t201.N[2], v202.A) annotation(Line(points = {{-48, -88}, {-50, -88}, {-50, -100}, {30, -100}}, color = {168, 123, 0}, thickness = 1));
  connect(v202.B, sink.A) annotation(Line(points = {{50, -100}, {70, -100}}, color = {168, 123, 0}, thickness = 1));
  connect(water.A, sink.A) annotation(Line(points = {{110, -76}, {110, -112}, {66, -112}, {66, -100}, {70, -100}}, color = {168, 123, 0}, thickness = 1));
  connect(t201.M[1], lt201.Measure) annotation(Line(points = {{-12, -88}, {20, -88}, {20, -80}}, color = {37, 99, 235}));
  connect(V201_Y, v201.Position) annotation(Line(points = {{-80, -30}, {-80, -52}}, color = {37, 99, 235}), __fabelica(analysis = "in"));
  connect(V202_Y, v202.Position) annotation(Line(points = {{40, -78}, {40, -92}}, color = {37, 99, 235}));
  connect(lt201.PV, LT201_PV) annotation(Line(points = {{31, -66}, {60, -66}}, color = {37, 99, 235}), __fabelica(analysis = "out"));
  annotation(experiment(StopTime = 20000, Interval = 20));
end LIC201;
