from ranger import Ranger
from forest_school import ForestSchool
from centre_error import CentreError
from OUage_classes import InfantOrangutan, JuvenileOrangutan, AdultOrangutan
from OtherWildlife import OtherWildlife
from enclosure import Enclosure
from lesson import Lesson
from feeding_task import FeedingTask
from health_check import HealthCheck
from alert import Alert
from feeding_alert import FeedingAlert
from check_alert import CheckAlert
from ReleaseAssessment import ReleaseAssessment
from animal import Animal
from orangutan import Orangutan

def oop_tour(school, ranger1, juvenile, infant, adult,    #[R6] Polymorphism 	#[R8] Exception handling   #[R9] User interface 

             hornbill, lesson1, feeding_task, health_task,
             release_assessment, alert_types):
    """Demonstrate the OOP requirements of ORIS.""" #[R10] Code organisation 


    print("\n===================================")
    print("          ORIS OOP TOUR")
    print("===================================")

    print("\n[R1] CLASS COLLABORATION")

    print("\n1. ForestSchool and Ranger")
    print("Registered Rangers:", len(school.rangers))

    print("\n2. ForestSchool and Animal")
    print("Registered Animals:", len(school.animals))

    print("\n3. ForestSchool and Enclosure")
    for enclosure in school.enclosures:
        print(enclosure)

    print("\n4. ForestSchool and Lesson")
    for lesson in school.lessons:
        print(lesson)

    print("\n5. Ranger and Animal")
    print(ranger1.feed_animal(juvenile))

    print("\n6. Lesson and Orangutan")
    demo_juvenile = JuvenileOrangutan(99, "Demo Mimi", 3)
    lesson1.teach(demo_juvenile)

    print("\n7. ReleaseAssessment and Orangutan")
    print(release_assessment.evaluate())

    print("\n8. Alert and Animal")
    for alert in alert_types:
        print(alert.message(juvenile))


    print("\n [R2]CONSTRUCTORS AND CLASS ATTRIBUTES")

    print("\nRanger Class Attribute:")
    print("Total Rangers:", Ranger.get_total_rangers())

    print("\nOrangutan Class Attribute:")
    print("Required Release Skill:", juvenile.RELEASE_SKILL)

    print("\nObject Information:")
    print("Ranger:", ranger1)
    print("Orangutan:", juvenile.name)


    print("\n[R3] ENCAPSULATION ")

    print("\nRanger Private Attributes:")
    print("Ranger Name:", ranger1.name)
    print("Ranger Role:", ranger1.role)

    print("\nDemo Orangutan Private Attribute:")
    print("Skill Level:", demo_juvenile.skill_level)

    print("\nUpdating Skill Level:")
    demo_juvenile.skill_level = 2
    print("New Skill Level:", demo_juvenile.skill_level)

    print("\nTesting Invalid Skill Level:")
    try:
        demo_juvenile.skill_level = -1
    except ValueError as error:
        print("Invalid value rejected:", error)


    print("\n[R4] ABSTRACTION")

    print("\nAbstract Class: CareActivity")

    print("\nFeeding Task:")
    print("Activity:", feeding_task.label())
    print("Valid:", feeding_task.validate())

    print("\nHealth Check Task:")
    print("Activity:", health_task.label())
    print("Valid:", health_task.validate())

    print("\n[R5] INHERITANCE ")

    print("\nParent Class: Animal")
    print("Orangutan inherits from Animal:", isinstance(juvenile, Animal))

    print("\nIntermediate Class: Orangutan")
    print("Juvenile inherits from Orangutan:", isinstance(juvenile, Orangutan))

    print("\nThree Orangutan Subclasses:")
    print("Infant:", isinstance(infant, Orangutan))
    print("Juvenile:", isinstance(juvenile, Orangutan))
    print("Adult:", isinstance(adult, Orangutan))

    print("\n[R6] POLYMORPHISM ")

    print("\nSame Method: eat()")
    animals = [infant, juvenile, adult]

    # [R6] Polymorphism: Overrides eat() for other wildlife species
    for animal in animals:
        print(animal.eat())

    print("\n[R7] CLASS METHOD AND STATIC METHOD")

    print("\nClass Method:")
    print("Total Rangers:", Ranger.get_total_rangers())

    print("\nStatic Method:")
    print("Is 'Aiman' a valid name?", Ranger.validate_name("Aiman"))
    print("Is an empty name valid?", Ranger.validate_name(""))

    print("\n[R8] CUSTOM EXCEPTIONS")

    print("\nTesting AccessDenied Exception:")

    try:
        school.feed_animal(None, juvenile)
    except CentreError as error:
        print("Custom Exception Caught:", error)

    print("\nProgram continues running after handling the exception.")

    print("\n[R9] MENU SEPARATION")
    print("Main menu is handled separately in main.py.")
    print("ForestSchool is a separate system class.")
    print("ForestSchool object:", type(school).__name__)

    print("\n[R10] MODULAR PROGRAM STRUCTURE")
    print("Main application uses multiple Python modules.")
    print("Current entry point: main.py")
    print("Example class module:", type(ranger1).__name__)
    print("Class documentation:", Ranger.__doc__)


    print("\n[DNA A0] MIXIN ---")

    print("\nTesting Mixin with Juvenile Orangutan:")
    juvenile.log_action("OOP Tour activity")

    print("\nTesting Mixin with Adult Orangutan:")
    adult.log_action("OOP Tour activity")

    print("\nMethod Resolution Order:")
    print(JuvenileOrangutan.__mro__)

    print("\n[DNA B4] RANDOM EVENTS")

    print("\nRandom Event Triggered:")
    school.trigger_random_event()


def main(): #[R8] Exception handling  #[R9] User interface 
    """Run the ORIS application.""" #[R10] Code organisation 


    school = ForestSchool()
    ranger1 = Ranger("R001", "Aiman", "Senior Ranger")
    ranger2 = Ranger("R002", "Sarah", "Junior Ranger")

    infant = InfantOrangutan(1, "Kiki", "Every 3 hours")
    juvenile = JuvenileOrangutan(2, "Mimi", 3)
    adult = AdultOrangutan(3, "Bobo", "Forest Zone A")

    hornbill = OtherWildlife(4,"Hana","Hornbill","Adult","Healthy","Wildlife Zone A")

    enclosure1 = Enclosure("Orangutan Zone A", 5)

    lesson1 = Lesson("Fruit Foraging","Survival Skill","Foraging")

    feeding_task = FeedingTask(2, "Monday", "8:00 AM", "Bananas", 1)

    
    health_task = HealthCheck(2, "Monday", "Healthy and active", 1)
  

    release_assessment = ReleaseAssessment(juvenile, 5)

    alert_types = [Alert(), FeedingAlert(), CheckAlert()]

    school.add_remove_animal(infant, "add")
    school.add_remove_animal(juvenile, "add")
    school.add_remove_animal(adult, "add")
    school.add_remove_animal(hornbill, "add")

    school.enclosures.append(enclosure1)
    school.schedule_lesson(lesson1)

    enclosure1.add_animals(infant)
    enclosure1.add_animals(juvenile)
    enclosure1.add_animals(adult)

    school.assign_ranger(ranger1)
    school.assign_ranger(ranger2)

    while True:
        print("\n===== ORIS: ORANGUTAN REHABILITATION SYSTEM =====")
        print("Group: GroupProjectORIS-A0B4-K39\n")
        print("1. View Forest School Report")
        print("2. OOP Tour")
        print("3. View Registered Rangers")
        print("4. Feed an Animal")
        print("5. View Enclosures")
        print("6. View Lessons")
        print("7. Teach an Orangutan")
        print("8. View Animal Alerts")
        print("9. Assess Orangutan for Release")
        print("10. Train Mimi for Release")
        print("0. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                school.show_reports()

            elif choice == "2":
                oop_tour(school,ranger1,juvenile,infant,adult,hornbill,lesson1,feeding_task,health_task,release_assessment,alert_types)
        

            elif choice == "3":
                print("\n===== REGISTERED RANGERS =====")
                for ranger in school.rangers:
                     print(ranger)
                     
            elif choice == "4":
                print("\n===== FEED AN ANIMAL =====")

                for animal in school.animals:
                    print(f"{animal.id}. {animal.name}")

                animal_id = input("Enter animal ID: ")

                selected_animal = None

                for animal in school.animals:
                    if str(animal.id) == animal_id:
                        selected_animal = animal

                if selected_animal is not None:
                    school.feed_animal(ranger1, selected_animal)
                else:
                    print("Animal not found.")

            elif choice == "5":
                print("\n===== ENCLOSURE DETAILS =====")

                for enclosure in school.enclosures:
                    print(enclosure)

            elif choice == "6":
                print("\n===== AVAILABLE LESSONS =====")

                for lesson in school.lessons:
                    print(lesson)

            elif choice == "7":
                print("\n===== TEACH AN ORANGUTAN =====")

                lesson1.teach(juvenile)

            elif choice == "8":
                print("\n===== AN8IMAL ALERTS =====")

                for alert in alert_types:
                    print(alert.message(juvenile))

            elif choice == "9":
                print("\n===== RELEASE ASSESSMENT =====")
                print(release_assessment.evaluate())
                print(release_assessment.generate_report())

            elif choice == "10":
                print("\n===== ORANGUTAN TRAINING =====")

                result = juvenile.train()
                print(result)

                print("Current Skill Level:", juvenile.skill_level)
                print("Release Ready:", juvenile.is_ready_for_release())

            elif choice == "0":
                print("Thank you for using ORIS!")
                break

            else:
                print("Invalid choice. Please try again.")

        except CentreError as error:
            print("ORIS Error:", error)

        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    main()
