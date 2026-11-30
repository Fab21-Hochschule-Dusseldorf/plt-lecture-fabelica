within lectures.HSD.EI.PLT.Examples;
model F101 "Förderband mit Schüttgutaufgabe und Bandwaage: die Aufgabe dosiert den Massenstrom, das Band trägt ihn in 20 s zur Bandwaage (Totzeit), der PI-Regler FIC101 stellt die Aufgabe nach dem Messwert der Waage"
  Fabelica.Interfaces.RealInput FIC101_SP(unit = "t/h", start = 100, min = 0, max = 200) "Sollwert des Massenstroms in t/h" annotation(Placement(transformation(origin = {-115, 0}, extent = {{-2, -2}, {2, 2}})));
  Modelica.Blocks.Continuous.LimPID fic101(controllerType = Modelica.Blocks.Types.SimpleController.PI, k = 0.05, Ti = 4, yMax = 100, yMin = 0, initType = Modelica.Blocks.Types.Init.InitialState, xi_start = 50/fic101.k) "Mengenregler: PI auf den Messwert der Bandwaage, sein Ausgang die Stellung der Aufgabe in %" annotation(Placement(transformation(origin = {-90, 0}, extent = {{-10, -10}, {10, 10}})));
  Modelica.Blocks.Continuous.FirstOrder feeder(k = 2, T = 4, initType = Modelica.Blocks.Types.Init.InitialOutput, y_start = 100) "Schüttgutaufgabe (Dosierschnecke): 2 t/h je % Stellung, sie folgt mit T = 4 s" annotation(Placement(transformation(origin = {-60, 0}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Interfaces.RealInput Z_AUFGABE(unit = "t/h", start = 0, min = -50, max = 50) "Störung der Aufgabe in t/h (das Schüttgut fließt schlechter: negativ)" annotation(Placement(transformation(origin = {-55, -20}, extent = {{-2, -2}, {2, 2}})));
  Modelica.Blocks.Math.Add aufgabe "Massenstrom an der Aufgabe: Dosierung und Störung" annotation(Placement(transformation(origin = {-30, 0}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Interfaces.RealOutput F_AUFGABE(unit = "t/h") "Massenstrom an der Aufgabe in t/h (in der Anlage nicht gemessen)" annotation(Placement(transformation(origin = {-5, 25}, extent = {{-2, -2}, {2, 2}})));
  Modelica.Blocks.Nonlinear.FixedDelay belt(delayTime = 30/1.5) "Band: 30 m von der Aufgabe bis zur Bandwaage bei 1,5 m/s, die Totzeit 20 s" annotation(Placement(transformation(origin = {10, 0}, extent = {{-10, -10}, {10, 10}})));
  Modelica.Blocks.Continuous.FirstOrder scale(T = 2, initType = Modelica.Blocks.Types.Init.InitialOutput, y_start = 100) "Bandwaage: Belastung mal Bandgeschwindigkeit, gefiltert mit T = 2 s" annotation(Placement(transformation(origin = {40, 0}, extent = {{-10, -10}, {10, 10}})));
  Fabelica.Interfaces.RealOutput FI101_PV(unit = "t/h") "Massenstrom an der Bandwaage in t/h" annotation(Placement(transformation(origin = {65, 0}, extent = {{-2, -2}, {2, 2}})));
equation
  connect(FIC101_SP, fic101.u_s) annotation(Line(points = {{-115, 0}, {-102, 0}}, color = {37, 99, 235}));
  connect(fic101.y, feeder.u) annotation(Line(points = {{-79, 0}, {-72, 0}}, color = {37, 99, 235}));
  connect(feeder.y, aufgabe.u1) annotation(Line(points = {{-49, 0}, {-45, 0}, {-45, 6}, {-42, 6}}, color = {37, 99, 235}));
  connect(Z_AUFGABE, aufgabe.u2) annotation(Line(points = {{-55, -20}, {-47, -20}, {-47, -6}, {-42, -6}}, color = {37, 99, 235}));
  connect(aufgabe.y, belt.u) annotation(Line(points = {{-19, 0}, {-2, 0}}, color = {37, 99, 235}));
  connect(aufgabe.y, F_AUFGABE) annotation(Line(points = {{-19, 0}, {-14, 0}, {-14, 25}, {-5, 25}}, color = {37, 99, 235}));
  connect(belt.y, scale.u) annotation(Line(points = {{21, 0}, {28, 0}}, color = {37, 99, 235}));
  connect(scale.y, FI101_PV) annotation(Line(points = {{51, 0}, {65, 0}}, color = {37, 99, 235}));
  connect(scale.y, fic101.u_m) annotation(Line(points = {{51, 0}, {56, 0}, {56, -35}, {-90, -35}, {-90, -12}}, color = {37, 99, 235}));
  annotation(experiment(StopTime = 600, Interval = 0.5));
end F101;
