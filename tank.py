class Tank:

   def __init__(self, name): # 에이미: 20% 내가: 80%
       self.name = name # name 은 받고, alive, ammo, armor 의 인스턴스 변수를 설정한다.
       self.alive = True
       self.ammo = 5 # ammo 의 초기값은 5 (초기 포탄 갯수)
       self.armor = 40 # armor 는 방어력으로 초기 40

   def __str__(self): # 인스턴스가 print 안에서 호출 될 때마다 상태 업데이트해줌.
       if self.alive: # 살아있는 경우
           return "%s (%i armor and %i shells left)" % (self.name, self.armor, self.ammo)
       else: # 죽은 경우
           return "%s is DEAD !" % self.name

   def fire_at(self, enemy): # 현재 인스턴스가 다른 인스턴스를 공격.
       if self.ammo > 0: # 쏠 수 있는 포탄이 남아있는 경우
           self.ammo -= 1  # 포탄 갯수가 감소
           print(self.name, " fires on ", enemy.name)
           enemy.hit() # 상대 탱크는 맞았기 때문에 맞았을 경우에 대한 메소드 실행.
       else:
           print(self.name, " has no shells!")

   def hit(self):
       self.armor -= 20 # 맞으면 기본 체력 20 감소
       print(self.name, " is hit !")
       if self.armor <= 0 : # 방어력이 없으면
           self.explode() # 폭발됨.

   def explode(self):
       self.alive = False
       print(self.name, " explodes !!!!")



tanks = {"a": Tank("Alice"), "b": Tank("Bob"), "c": Tank("Crane")}
alive_tanks = len(tanks)

while alive_tanks > 1: # 살아남은 탱크가 하나보다 많은 동안.

    for tank_name in sorted(tanks):
        print(tank_name, tanks[tank_name])

    first = input("Who fires (select from a, b, c)?").lower()
    second = input("Who at (select from a, b, c) ?").lower()

    try: # 실행
        first_tank = tanks[first]
        second_tank = tanks[second] # 첫번째 두번째 탱크 할당.

    except KeyError as name : # KeyError 인 경우 에러를 name 에 담은 후. Exception as e
        print("No such Tank!", name) # 에러 메세지 출력.
        continue

    print("*"*30)

    first_tank.fire_at(second_tank) # 첫번째 탱크가 두번째 탱크를 공격
    if not second_tank.alive:
        alive_tanks -= 1

    print("*"*30)

for tank in tanks.values():
    if tank.alive: # 살아남은 탱크 하나에 대해 다음 출력함.
        print(tank.name, " is the winner !")
        break