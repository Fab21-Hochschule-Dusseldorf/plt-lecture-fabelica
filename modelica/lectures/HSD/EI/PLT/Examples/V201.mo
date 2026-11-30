within lectures.HSD.EI.PLT.Examples;
model V201 "Regelventil FV201 am Ende einer Rohrleitung von 150 m (DN40, neues gezogenes Stahlrohr): Vordruck 4 bar, Abfluss bei 1 bar, also 3 bar über der Anlage; die Stellung als Eingang, Durchfluss und Druck vor dem Ventil als Ausgänge"
  inner Modelica.Fluid.System system "Schwerkraft, Umgebung: für Modelica.Fluid" annotation(Placement(transformation(origin = {-100, 56}, extent = {{-4, -4}, {4, 4}})));
  Fabelica.Process.Net.PressureBoundary src(Pressure = 4, Temperature = 20, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Vordruck 4 bar, Wasser 20 degC" annotation(Placement(transformation(origin = {-100, 20}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Fittings.Pipe pipe(Diameter = 40, Length = 150, Roughness = 0.006, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Rohrleitung: 150 m, Innendurchmesser 40 mm, Rauheit 0,006 mm" annotation(Placement(transformation(origin = {-60, 20}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Measurements.MeasuringPoint fm201(redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) annotation(Placement(transformation(origin = {-20, 20}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Measurements.FlowIndicator fi201(Unit = Fabelica.Process.Measurements.FlowUnit.m3_h) annotation(Placement(transformation(origin = {-20, 50}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Measurements.PressureIndicator pi201 annotation(Placement(transformation(origin = {30, 50}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Valves.ControlValve fv201(Kvs = 20, Characteristic = Fabelica.Process.Valves.ValveCharacteristic.Linear, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Regelventil, lineare Kennlinie, Kvs 20 m3/h" annotation(Placement(transformation(origin = {65, 20}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Process.Net.PressureBoundary sink(Pressure = 1, redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Abfluss, 1 bar" annotation(Placement(transformation(origin = {100, 20}, extent = {{10, -10}, {-10, 10}})));
  Fabelica.Process.Net.NetMedium water(redeclare package Medium = Modelica.Media.Water.ConstantPropertyLiquidWater) "Wasser" annotation(Placement(transformation(origin = {83, 36}, extent = {{-6, -6}, {6, 6}})));
  Fabelica.Interfaces.RealInput FV201_Y(start = 100, min = 0, max = 100) "Stellung des Regelventils FV201 in %" annotation(Placement(transformation(origin = {65, 44}, extent = {{-2, -2}, {2, 2}}, rotation = -90)));
  Fabelica.Interfaces.RealOutput FI201_PV "Durchfluss in m3/h" annotation(Placement(transformation(origin = {-1, 54}, extent = {{-2, -2}, {2, 2}})));
  Fabelica.Interfaces.RealOutput PI201_PV "Druck vor dem Ventil in bar (absolut)" annotation(Placement(transformation(origin = {49, 54}, extent = {{-2, -2}, {2, 2}})));
equation
  connect(src.A, pipe.A) annotation(Line(points = {{-90, 20}, {-70, 20}}, color = {168, 123, 0}, thickness = 1));
  connect(pipe.B, fm201.A) annotation(Line(points = {{-50, 20}, {-30, 20}}, color = {168, 123, 0}, thickness = 1));
  connect(fm201.B, fv201.A) annotation(Line(points = {{-10, 20}, {55, 20}}, color = {168, 123, 0}, thickness = 1));
  connect(fv201.B, sink.A) annotation(Line(points = {{75, 20}, {90, 20}}, color = {168, 123, 0}, thickness = 1));
  connect(water.A, sink.A) annotation(Line(points = {{83, 30}, {83, 20}, {90, 20}}, color = {168, 123, 0}, thickness = 1));
  connect(fm201.Measure, fi201.Measure) annotation(Line(points = {{-20, 24}, {-20, 40}}, color = {37, 99, 235}));
  connect(fm201.Measure, pi201.Measure) annotation(Line(points = {{-20, 24}, {-20, 32}, {30, 32}, {30, 40}}, color = {37, 99, 235}));
  connect(fi201.PV, FI201_PV) annotation(Line(points = {{-9, 54}, {-1, 54}}, color = {37, 99, 235}));
  connect(pi201.PV, PI201_PV) annotation(Line(points = {{41, 54}, {49, 54}}, color = {37, 99, 235}));
  connect(FV201_Y, fv201.Position) annotation(Line(points = {{65, 44}, {65, 28}}, color = {37, 99, 235}));
  annotation(experiment(StopTime = 10, Interval = 0.1));
end V201;
