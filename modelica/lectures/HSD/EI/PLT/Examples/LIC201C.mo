within lectures.HSD.EI.PLT.Examples;
model LIC201C "Der Regler LIC201 allein (Praktikum: Modellprädiktive Regelung auf der SPS, Aufgabe 4): was auf die SPS geht; exportiert als Funktionsbaustein LIC201C mit den Eingängen SP und PV und dem Ausgang Y"
  Fabelica.Interfaces.RealInput SP "Sollwert des Füllstands in m" annotation(Placement(transformation(origin = {-60, 4}, extent = {{-2, -2}, {2, 2}})));
  Fabelica.Interfaces.RealInput PV "Füllstand in m" annotation(Placement(transformation(origin = {-60, -4}, extent = {{-2, -2}, {2, 2}})));
  Fabelica.Interfaces.RealOutput Y "Stellung des Zulaufventils in %" annotation(Placement(transformation(origin = {40, 0}, extent = {{-2, -2}, {2, 2}})));
  Fabelica.Automation.Predictive.LinearMPC lic201(States = 1, A = [-0.000368408], B = {7.87374e-5}, C = {1}, D = 0, U0 = 13, Y0 = 1.38984, Ts = 2, Horizon = 60) "Modellprädiktiver Füllstandsregler, wie in LIC201R" annotation(Placement(transformation(origin = {0, 0}, extent = {{-16, -10}, {16, 10}})));
equation
  connect(SP, lic201.SP) annotation(Line(points = {{-60, 4}, {-17.625, 4}}, color = {37, 99, 235}));
  connect(PV, lic201.PV) annotation(Line(points = {{-60, -4}, {-17.625, -4}}, color = {37, 99, 235}));
  connect(lic201.Y, Y) annotation(Line(points = {{17.625, 0}, {40, 0}}, color = {37, 99, 235}));
  annotation(experiment(StopTime = 720, Interval = 1));
end LIC201C;
