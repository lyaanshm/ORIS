from ranger import Ranger #i test first, later farah can add her's

ranger1 = Ranger("R001", "Aiman", "Senior Ranger")
ranger2 = Ranger("R002", "Sarah", "Junior Ranger")

print(ranger1)
print(ranger2)

print("Total Rangers:", Ranger.get_total_rangers())

print(Ranger.validate_name("Aiman"))
print(Ranger.validate_name(""))