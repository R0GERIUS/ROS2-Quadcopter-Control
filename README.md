# ROS2 Quadcopter Control

Ez a csomag egy egyszerű, oktatási célú quadcopter vezérlőrendszer ROS2 alatt. A projekt tartalmaz magasság-szabályozó, magasságszkenner, manuális vezérlő és szenzor-logolási modulokat.

**Fontos megjegyzés a ROS2 verzióról:**
- A csomag és a hozzá tartozó Gazebo-összeköttetés stabil működéséhez **erősen ajánlott a ROS2 Jazzy** használata a ROS2 Humble helyett. Ennek oka, hogy Humble alatt a Gazebo bridge (gazebo_ros_pkgs <-> ROS2 bridge) problémákat okozhat és nem működik megbízhatóan bizonyos Gazebo / plugin verziókkal. Ha szimulációt vagy Gazebo-integrációt tervezel, válaszd a Jazzy disztribúciót és a hozzá javasolt Gazebo verziót.

## Tartalom

- `quadcopter_control/altitude_controller.py` — magasság tartó logika.
- `quadcopter_control/altitude_scanner.py` — szenzor adatgyűjtés / szkennelés.
- `quadcopter_control/manual_control.py` — kézi vezérlő beviteli interfész.
- `quadcopter_control/__init__.py` — csomag inicializálása.
- `launch/quadcopter_launch.py` — indító launch fájl.

## Követelmények

- Operációs rendszer: Linux (tesztelve Ubuntu-alapú környezetekben).
- ROS2 disztribúció: **Jazzy (ajánlott)**. Humble használata esetén a Gazebo bridge problémák előfordulhatnak.
- Python 3.12 (a telepített `site-packages` alapján).
- Gazebo / Ignition kompatibilitás: válaszd a ROS2 Jazzy-hez ajánlott Gazebo verziót (ellenőrizd a `gazebo_ros_pkgs` kompatibilitását).

## Telepítés és build (példa)

1. Forráskód klónozása vagy elhelyezése egy ROS2 workspace-ben (`ros2_ws`):

```bash
# a workspace gyökérben
cd ~/ros2_ws
colcon build --packages-select quadcopter_control
source install/setup.bash
```

2. Ha még nincs telepítve a függőség (például `gazebo_ros_pkgs`), telepítsd a Jazzy-hez ajánlott verziót a disztribúció dokumentációja szerint.

## Futtatás

Indítsd el az indító fájlt (példa):

```bash
source ~/ros2_ws/install/setup.bash
ros2 launch quadcopter_control quadcopter_launch.py
```

Győződj meg róla, hogy a Gazebo és a `gazebo_ros` csomagok a ROS2 disztribúciódhoz illeszkedő verziók.

## Működés és modulok

- `altitude_controller`: fogad magasság referenciát és PID-szerű vezérléssel állítja a meghajtó jelét.
- `altitude_scanner`: gyűjti és naplózza a szenzor adatokat (pl. barométer, lidar-hoz kapcsolódó adatok).
- `manual_control`: lehetőséget ad a kézi vezérlésre (teleop, joystick vagy telemetria input legyűjtése).
- `sensor_logger`: naplózza a kiválasztott topicokat fájlba.

Ezek a modulok ROS2 node-ként futnak; a pontos node neveket és topicokat a forráskódban találod (pl. `altitude_controller.py` belsejében deklarált nevek).

## Gazebo bridge probléma — miért Jazzy?

- A Humble disztribúció környezetében ismert és reprodukálható esetekben a Gazebo és a ROS2 közötti bridge (a `gazebo_ros_pkgs` és a `ros-bridge` komponensek) inkompatibilitást mutatnak bizonyos kombinációkban. Ez különösen akkor jelentkezik, ha a Gazebo pluginok, az Ignition/Gazebo verzió vagy a ros2-gazebo csomagok nem pontosan a Humble-hez illeszkedő kiadásúak.
- A Jazzy disztribúcióhoz köthető Gazebo- és bridge-kiadások frissebb karbantartást és jobb kompatibilitást biztosítanak a projekt által használt pluginokkal és interfészekkel. Ezért, ha Gazebo-szimulációt tervezel (vagy már találkoztál a bridge hibáival Humble alatt), erősen ajánlott Jazzy-re váltani.

Ajánlott lépések Gazebo használata esetén:

1. Telepítsd a ROS2 Jazzy-t egy külön környezetbe vagy gépre.
2. A Jazzy-hez ajánlott Gazebo verziót telepítsd (ellenőrizd a `gazebo_ros_pkgs` dokumentációját).
3. Forrásold a Jazzy workspace-t és építsd újra a projektet.

## Tesztelés

Projektgyökérben található `test/` mappában néhány alapvető ellenőrző teszt (`flake8`, `pep257`, szerzői jogi ellenőrzés). Futtatás:

```bash
# a workspace gyökérben
pytest src/quadcopter_control/test
```
