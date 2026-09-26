import random
import time


# ============================================================
# CHEMPREP NIGERIA
# JAMB CHEMISTRY CBT MOCK TEST
# ============================================================


# -----------------------------
# QUESTION BANK
# -----------------------------

questions = [

    {
        "topic": "Matter and Separation",
        "question": "Which of the following is matter?",
        "options": ["A. Light", "B. Heat", "C. Air", "D. Sound"],
        "answer": "C",
        "explanation": "Air is matter because it has mass and occupies space."
    },

    {
        "topic": "Matter and Separation",
        "question": "Which state of matter has a fixed volume but no fixed shape?",
        "options": ["A. Solid", "B. Liquid", "C. Gas", "D. Plasma"],
        "answer": "B",
        "explanation": "A liquid has a fixed volume but takes the shape of its container."
    },

    {
        "topic": "Matter and Separation",
        "question": "Which method is most suitable for separating sand from water?",
        "options": ["A. Filtration", "B. Distillation", "C. Sublimation", "D. Chromatography"],
        "answer": "A",
        "explanation": "Filtration separates an insoluble solid from a liquid. Sand does not dissolve in water."
    },

    {
        "topic": "Matter and Separation",
        "question": "Which method can be used to obtain pure water from salt solution?",
        "options": ["A. Filtration", "B. Distillation", "C. Decantation", "D. Evaporation only"],
        "answer": "B",
        "explanation": "Distillation involves vaporizing the water and then condensing the vapour to obtain pure water."
    },

    {
        "topic": "Elements",
        "question": "Which of these is an element?",
        "options": ["A. Water", "B. Oxygen", "C. Salt", "D. Sugar"],
        "answer": "B",
        "explanation": "Oxygen is an element because it contains only one type of atom."
    },

    {
        "topic": "Elements",
        "question": "Which of the following is a chemical element?",
        "options": ["A. Sodium", "B. Water", "C. Carbon dioxide", "D. Sodium chloride"],
        "answer": "A",
        "explanation": "Sodium is an element because it consists of only one type of atom."
    },

    {
        "topic": "Atomic Structure",
        "question": "Which particle has a negative charge?",
        "options": ["A. Proton", "B. Neutron", "C. Electron", "D. Nucleus"],
        "answer": "C",
        "explanation": "An electron has a negative electrical charge."
    },

    {
        "topic": "Atomic Structure",
        "question": "Which particle is found in the nucleus of an atom?",
        "options": ["A. Electron only", "B. Proton only", "C. Proton and neutron", "D. Electron and proton"],
        "answer": "C",
        "explanation": "The nucleus contains protons and neutrons. Electrons occupy regions around the nucleus."
    },

    {
        "topic": "Atomic Structure",
        "question": "The atomic number of an element is equal to the number of its:",
        "options": ["A. Neutrons", "B. Protons", "C. Nucleons", "D. Shells"],
        "answer": "B",
        "explanation": "The atomic number is the number of protons in the nucleus of an atom."
    },

    {
        "topic": "Atomic Structure",
        "question": "Atoms of the same element having different numbers of neutrons are called:",
        "options": ["A. Ions", "B. Molecules", "C. Isotopes", "D. Compounds"],
        "answer": "C",
        "explanation": "Isotopes are atoms of the same element with the same number of protons but different numbers of neutrons."
    },

    {
        "topic": "Compounds",
        "question": "What is the chemical formula for water?",
        "options": ["A. CO2", "B. H2O", "C. O2", "D. NaCl"],
        "answer": "B",
        "explanation": "Water contains two hydrogen atoms and one oxygen atom, so its formula is H2O."
    },

    {
        "topic": "Compounds",
        "question": "Which of the following is a compound?",
        "options": ["A. Iron", "B. Oxygen", "C. Water", "D. Copper"],
        "answer": "C",
        "explanation": "Water is a compound because hydrogen and oxygen are chemically combined in a fixed ratio."
    },

    {
        "topic": "Mixtures",
        "question": "Which of these is a mixture?",
        "options": ["A. Oxygen", "B. Gold", "C. Air", "D. Water"],
        "answer": "C",
        "explanation": "Air is a mixture because it contains different gases."
    },

    {
        "topic": "Mixtures",
        "question": "Which of the following is a mixture of two or more gases?",
        "options": ["A. Oxygen", "B. Nitrogen", "C. Air", "D. Hydrogen"],
        "answer": "C",
        "explanation": "Air is a mixture containing several gases, including nitrogen and oxygen."
    },

    {
        "topic": "Periodic Table",
        "question": "Elements in the same group of the periodic table generally have the same number of:",
        "options": ["A. Electron shells", "B. Valence electrons", "C. Neutrons", "D. Nucleons"],
        "answer": "B",
        "explanation": "Elements in the same group generally have the same number of electrons in their outermost shell, called valence electrons."
    },

    {
        "topic": "Periodic Table",
        "question": "Which of the following is a noble gas?",
        "options": ["A. Chlorine", "B. Oxygen", "C. Neon", "D. Hydrogen"],
        "answer": "C",
        "explanation": "Neon is a noble gas found in Group 18 of the periodic table."
    },

    {
        "topic": "Chemical Bonding",
        "question": "An ionic bond is formed by the:",
        "options": [
            "A. Sharing of electrons",
            "B. Transfer of electrons",
            "C. Sharing of protons",
            "D. Transfer of neutrons"
        ],
        "answer": "B",
        "explanation": "An ionic bond is formed when electrons are transferred from one atom to another, usually from a metal to a non-metal."
    },

    {
        "topic": "Chemical Bonding",
        "question": "A covalent bond is formed when atoms:",
        "options": [
            "A. Transfer electrons",
            "B. Lose protons",
            "C. Share electrons",
            "D. Gain neutrons"
        ],
        "answer": "C",
        "explanation": "A covalent bond is formed when atoms share electrons."
    },

    {
        "topic": "Chemical Formulae and Equations",
        "question": "What is the chemical formula for carbon dioxide?",
        "options": [
            "A. CO",
            "B. CO2",
            "C. C2O",
            "D. C2O2"
        ],
        "answer": "B",
        "explanation": "Carbon dioxide contains one carbon atom and two oxygen atoms, so its formula is CO2."
    },

    {
        "topic": "Chemical Formulae and Equations",
        "question": "Which of the following is the correctly balanced equation for the formation of water?",
        "options": [
            "A. H2 + O2 → H2O",
            "B. 2H2 + O2 → 2H2O",
            "C. H2 + 2O2 → H2O",
            "D. 2H2 + 2O2 → H2O"
        ],
        "answer": "B",
        "explanation": "The equation is balanced because there are 4 hydrogen atoms and 2 oxygen atoms on both sides."
    },

    {
        "topic": "Mole Concept and Stoichiometry",
        "question": "What is the relative molecular mass of H2O? (H = 1, O = 16)",
        "options": [
            "A. 16",
            "B. 17",
            "C. 18",
            "D. 20"
        ],
        "answer": "C",
        "explanation": "H2O contains two hydrogen atoms and one oxygen atom. Mr = (2 × 1) + 16 = 18."
    },

    {
        "topic": "Mole Concept and Stoichiometry",
        "question": "How many moles are present in 18 g of water? (Molar mass of H2O = 18 g/mol)",
        "options": [
            "A. 0.5 mol",
            "B. 1 mol",
            "C. 2 mol",
            "D. 18 mol"
        ],
        "answer": "B",
        "explanation": "Number of moles = mass ÷ molar mass. Therefore, 18 g ÷ 18 g/mol = 1 mol."
    },

    {
        "topic": "Gas Laws",
        "question": "According to Boyle's law, at constant temperature, the pressure of a fixed mass of gas is:",
        "options": [
            "A. Directly proportional to its volume",
            "B. Inversely proportional to its volume",
            "C. Equal to its volume",
            "D. Independent of its volume"
        ],
        "answer": "B",
        "explanation": "Boyle's law states that pressure is inversely proportional to volume when temperature and amount of gas remain constant."
    },

    {
        "topic": "Gas Laws",
        "question": "A gas occupies 2 L at a pressure of 1 atm. If the temperature remains constant and the pressure is increased to 2 atm, what will be the new volume?",
        "options": [
            "A. 1 L",
            "B. 2 L",
            "C. 3 L",
            "D. 4 L"
        ],
        "answer": "A",
        "explanation": "Using Boyle's law, P1V1 = P2V2. Therefore, 1 × 2 = 2 × V2, so V2 = 1 L."
    },

    {
        "topic": "Acids, Bases and Salts",
        "question": "Which of the following is an acid?",
        "options": [
            "A. Sodium hydroxide",
            "B. Hydrochloric acid",
            "C. Sodium chloride",
            "D. Calcium oxide"
        ],
        "answer": "B",
        "explanation": "Hydrochloric acid (HCl) is an acid. It produces hydrogen ions (H+) when dissolved in water."
    },

    {
        "topic": "Acids, Bases and Salts",
        "question": "What is formed when an acid reacts with a base?",
        "options": [
            "A. Salt and water",
            "B. Oxygen and hydrogen",
            "C. Metal and water",
            "D. Carbon and oxygen"
        ],
        "answer": "A",
        "explanation": "An acid reacts with a base in a neutralization reaction to form salt and water."
    },

    {
        "topic": "Redox Reactions",
        "question": "Oxidation can be described as the:",
        "options": [
            "A. Gain of electrons",
            "B. Loss of electrons",
            "C. Gain of neutrons",
            "D. Loss of protons"
        ],
        "answer": "B",
        "explanation": "Oxidation involves the loss of electrons."
    },

    {
        "topic": "Redox Reactions",
        "question": "Reduction can be described as the:",
        "options": [
            "A. Loss of electrons",
            "B. Gain of electrons",
            "C. Loss of neutrons",
            "D. Gain of protons"
        ],
        "answer": "B",
        "explanation": "Reduction involves the gain of electrons."
    },

    {
        "topic": "Organic Chemistry",
        "question": "Which of the following is an organic compound?",
        "options": [
            "A. Sodium chloride",
            "B. Methane",
            "C. Water",
            "D. Calcium carbonate"
        ],
        "answer": "B",
        "explanation": "Methane (CH4) is an organic compound because it contains carbon and hydrogen."
    },

    {
        "topic": "Organic Chemistry",
        "question": "What is the general formula of alkanes?",
        "options": [
            "A. CnH2n",
            "B. CnH2n+2",
            "C. CnH2n-2",
            "D. CnHn"
        ],
        "answer": "B",
        "explanation": "Alkanes are saturated hydrocarbons and have the general formula CnH2n+2."
    },

    {
        "topic": "Metals",
        "question": "Which of the following is a metal?",
        "options": [
            "A. Sulfur",
            "B. Chlorine",
            "C. Iron",
            "D. Oxygen"
        ],
        "answer": "C",
        "explanation": "Iron is a metal. It has typical metallic properties such as good electrical conductivity and strength."
    },

    {
        "topic": "Metals",
        "question": "Which property is generally associated with metals?",
        "options": [
            "A. Poor electrical conductivity",
            "B. Ability to conduct electricity",
            "C. Being easily broken into powder",
            "D. Having no lustre"
        ],
        "answer": "B",
        "explanation": "Metals generally conduct electricity because they contain mobile electrons that can carry electric charge."
    },

    {
        "topic": "Non-metals",
        "question": "Which of the following is a non-metal?",
        "options": [
            "A. Copper",
            "B. Iron",
            "C. Sulfur",
            "D. Aluminium"
        ],
        "answer": "C",
        "explanation": "Sulfur is a non-metal. It does not have the typical properties of metals."
    },

    {
        "topic": "Non-metals",
        "question": "Which of the following is a characteristic property of most non-metals?",
        "options": [
            "A. Good electrical conductivity",
            "B. High malleability",
            "C. Poor electrical conductivity",
            "D. Metallic lustre"
        ],
        "answer": "C",
        "explanation": "Most non-metals are poor conductors of electricity, although there are some exceptions."
    },

    {
        "topic": "Chemical Equilibrium",
        "question": "A chemical reaction is said to be at equilibrium when:",
        "options": [
            "A. The reaction has completely stopped",
            "B. The reactants have been completely used up",
            "C. The forward and reverse reactions occur at equal rates",
            "D. Only the forward reaction occurs"
        ],
        "answer": "C",
        "explanation": "At chemical equilibrium, the forward and reverse reactions continue but occur at equal rates."
    },

    {
        "topic": "Chemical Equilibrium",
        "question": "Which change can affect the position of equilibrium in a reversible reaction?",
        "options": [
            "A. Change in concentration",
            "B. Change in the name of the substance",
            "C. Change in the colour of the container",
            "D. Change in the label on the container"
        ],
        "answer": "A",
        "explanation": "Changing the concentration of a reactant or product can shift the position of equilibrium."
    },

    {
        "topic": "Atomic Structure",
        "question": "Which particle has no electrical charge?",
        "options": [
            "A. Proton",
            "B. Electron",
            "C. Neutron",
            "D. Ion"
        ],
        "answer": "C",
        "explanation": "A neutron has no electrical charge. A proton is positive while an electron is negative."
    },

    {
        "topic": "Periodic Table",
        "question": "Which element has the chemical symbol Na?",
        "options": [
            "A. Nitrogen",
            "B. Sodium",
            "C. Neon",
            "D. Nickel"
        ],
        "answer": "B",
        "explanation": "Na is the chemical symbol for sodium."
    },

    {
        "topic": "Chemical Bonding",
        "question": "Which type of bond is present between the atoms in a water molecule?",
        "options": [
            "A. Ionic bond",
            "B. Covalent bond",
            "C. Metallic bond",
            "D. Hydrogen bond only"
        ],
        "answer": "B",
        "explanation": "The hydrogen and oxygen atoms in a water molecule are joined by covalent bonds through sharing of electrons."
    },

    {
        "topic": "Chemical Formulae and Equations",
        "question": "What is the chemical formula of sodium chloride?",
        "options": [
            "A. NaCl",
            "B. Na2Cl",
            "C. NaCl2",
            "D. SCl"
        ],
        "answer": "A",
        "explanation": "Sodium chloride contains sodium ions and chloride ions in a 1:1 ratio, giving the formula NaCl."
    },

    {
        "topic": "Mole Concept and Stoichiometry",
        "question": "What is the molar mass of oxygen gas, O2? (O = 16)",
        "options": [
            "A. 16 g/mol",
            "B. 18 g/mol",
            "C. 32 g/mol",
            "D. 34 g/mol"
        ],
        "answer": "C",
        "explanation": "O2 contains two oxygen atoms. Therefore, its molar mass is 2 × 16 = 32 g/mol."
    },

    {
        "topic": "Gas Laws",
        "question": "Which quantity must remain constant when Boyle's law is applied?",
        "options": [
            "A. Temperature",
            "B. Pressure",
            "C. Volume",
            "D. Mass of the container"
        ],
        "answer": "A",
        "explanation": "Boyle's law relates pressure and volume for a fixed mass of gas at constant temperature."
    },

    {
        "topic": "Acids, Bases and Salts",
        "question": "Which substance can be used to test whether a solution is acidic or alkaline?",
        "options": [
            "A. Litmus paper",
            "B. Sand",
            "C. Copper wire",
            "D. Sodium chloride"
        ],
        "answer": "A",
        "explanation": "Litmus is an indicator that changes colour depending on whether a solution is acidic or alkaline."
    },

    {
        "topic": "Organic Chemistry",
        "question": "Which of the following is an alkane?",
        "options": [
            "A. Ethene",
            "B. Ethyne",
            "C. Ethane",
            "D. Ethanol"
        ],
        "answer": "C",
        "explanation": "Ethane (C2H6) is an alkane. Alkanes contain only single carbon-carbon bonds."
    }
]


# -----------------------------
# SELECT 40 QUESTIONS
# -----------------------------
if __name__ == "__main__":

    selected_questions = questions.copy()

    random.shuffle(selected_questions)

    selected_questions = selected_questions[:40]


    # -----------------------------
    # STORE STUDENT ANSWERS
    # -----------------------------

    student_answers = [""] * len(selected_questions)


    # -----------------------------
    # CURRENT QUESTION
    # -----------------------------

    question_number = 0


    # -----------------------------
    # EXAM TIME
    # -----------------------------

    # 5 minutes for testing.
    # We can change this later.

    exam_duration = 5 * 60


    # -----------------------------
    # SHOW QUESTION STATUS
    # -----------------------------

    def show_question_status():

        print()
        print("Questions:")

        for i in range(len(selected_questions)):

            if i == question_number:

                symbol = "●"

            elif student_answers[i] != "":

             symbol = "✓"

            else:

                symbol = "-"

            print(str(i + 1) + symbol, end="   ")

            if (i + 1) % 5 == 0:

                print()

        print()


    # -----------------------------
    # START SCREEN
    # -----------------------------

    print()
    print("================================")
    print("        CHEMPREP NIGERIA")
    print("================================")

    print()
    print("        JAMB CHEMISTRY")
    print("          MOCK TEST")

    print()
    print("Number of Questions:", len(selected_questions))
    print("Time: 5 minutes")

    print()
    input("Press ENTER to start the exam...")


    # IMPORTANT:
    # Timer starts AFTER the student presses ENTER.

    start_time = time.time()


    # ============================================================
    # EXAM LOOP
    # ============================================================

    while question_number < len(selected_questions):

        # -----------------------------
        # CHECK TIME
        # -----------------------------

        elapsed_time = time.time() - start_time

        remaining_time = exam_duration - elapsed_time
        minutes = int(remaining_time // 60)
        seconds = int(remaining_time % 60)

        print(
            "Time remaining:",
            str(minutes).zfill(2) + ":" + str(seconds).zfill(2)
        )
        
    
        if remaining_time <= 0:

            print()
            print("TIME IS UP!")

            break


        # -----------------------------
        # GET CURRENT QUESTION
        # -----------------------------

        question = selected_questions[question_number]


        # SHOW QUESTION STATUS
        # -----------------------------

        show_question_status()


        # -----------------------------
        # SHOW QUESTION
        # -----------------------------

        print()
        print("==============================")
        print(
            "Question",
            question_number + 1,
            "of",
            len(selected_questions)
        )
        print("==============================")


        print(
            str(question_number + 1)
            + ". "
            + question["question"]
        )


        # -----------------------------
        # SHOW OPTIONS
        # -----------------------------

        for option in question["options"]:

            print(option)


        # -----------------------------
        # SHOW PREVIOUS ANSWER
        # -----------------------------

        if student_answers[question_number] != "":

            
            print(
                "Previous answer:",
                student_answers[question_number]
            )


        print()


        # -----------------------------
        # USER COMMAND
        # -----------------------------

        answer = input(
            "A-D = Answer | "
            "N = Next | "
            "P = Previous | "
            "Number = Jump | "
            "S = Submit: "
        ).upper()


        # ========================================================
        # NEXT
        # ========================================================

        if answer == "N":

            if question_number < len(selected_questions) - 1:

                question_number = question_number + 1

            else:

                print()
                print("This is the last question.")


        # ========================================================
        # PREVIOUS
        # ========================================================

        elif answer == "P":

            if question_number > 0:

                question_number = question_number - 1

            else:

                print()
                print("This is the first question.")


        # ========================================================
        # SUBMIT
        # ========================================================

        elif answer == "S":

            answered = 0


            for student_answer in student_answers:

                if student_answer != "":

                    answered = answered + 1


            unanswered = len(selected_questions) - answered


            print()

            print(
                "You have answered",
                answered,
                "out of",
                len(selected_questions),
                "questions."
            )


            if unanswered > 0:

                print(
                    "You still have",
                    unanswered,
                    "unanswered question(s)."
                )


            confirm = input(
                "Submit exam? (Y/N): "
            ).upper()


            if confirm == "Y":

                break


        # ========================================================
        # JUMP TO QUESTION
        # ========================================================

        elif answer.isdigit():

            number = int(answer)


            if 1 <= number <= len(selected_questions):

                question_number = number - 1

            else:

                print()
                print("Invalid question number.")


        # ========================================================
        # ANSWER QUESTION
        # ========================================================

        elif answer in ["A", "B", "C", "D"]:

            student_answers[question_number] = answer


            # Automatically move to next question

            if question_number < len(selected_questions) - 1:

                question_number = question_number + 1


        # ========================================================
        # INVALID INPUT
        # ========================================================

        else:

            print()

            print(
                "Please enter A, B, C, D, N, P, "
                "a question number, or S."
            )


    # ============================================================
    # CALCULATE RESULT
    # ============================================================

    score = 0

    wrong = 0

    unanswered = 0


    for i in range(len(selected_questions)):

        if student_answers[i] == "":

            unanswered = unanswered + 1


        elif student_answers[i] == selected_questions[i]["answer"]:

            score = score + 1


        else:

            wrong = wrong + 1


    # ============================================================
    # SHOW RESULT
    # ============================================================

    print()
    print("================================")
    print("        CHEMISTRY RESULT")
    print("================================")

    print(
        "Total Questions:",
        len(selected_questions)
    )

    print(
        "Correct:",
        score
    )

    print(
        "Wrong:",
        wrong
    )

    print(
        "Unanswered:",
        unanswered
    )

    print()

    print(
        "Score:",
        score,
        "/",
        len(selected_questions)
    )


    percentage = (
        score / len(selected_questions)
    ) * 100


    print(
        "Percentage:",
        round(percentage, 2),
        "%"
    )


    # ============================================================
    # REVIEW MENU
    # ============================================================

    while True:

        print()
        print("================================")
        print("          REVIEW MENU")
        print("================================")

        print("1. View all questions")
        print("2. View mistakes only")
        print("3. Exit")


        choice = input(
            "Choose an option: "
        )


        # ========================================================
        # FULL REVIEW
        # ========================================================

        if choice == "1":

            print()
            print("================================")
            print("          FULL REVIEW")
            print("================================")


            for i in range(len(selected_questions)):

                question = selected_questions[i]

                student_answer = student_answers[i]


                print()
                print("------------------------------")

                print(
                    "QUESTION",
                    i + 1
                )

                print("------------------------------")


                print(
                    question["question"]
                )


                print(
                    "Your answer:",
                    student_answer
                    if student_answer != ""
                    else "Not answered"
                )


                print(
                    "Correct answer:",
                    question["answer"]
                )


                if student_answer == question["answer"]:

                    print(
                        "Result: CORRECT"
                    )

                else:

                    print(
                        "Result: INCORRECT"
                    )


                print(
                    "Explanation:",
                    question["explanation"]
                )


        # ========================================================
        # MISTAKES ONLY
        # ========================================================

        elif choice == "2":

            print()
            print("================================")
            print("         YOUR MISTAKES")
            print("================================")


            mistakes_found = False


            for i in range(len(selected_questions)):

                question = selected_questions[i]

                student_answer = student_answers[i]


                if student_answer != question["answer"]:

                    mistakes_found = True


                    print()
                    print("------------------------------")

                    print(
                        "QUESTION",
                        i + 1
                    )

                    print("------------------------------")


                    print(
                        question["question"]
                    )


                    print(
                        "Your answer:",
                        student_answer
                        if student_answer != ""
                        else "Not answered"
                    )


                    print(
                        "Correct answer:",
                        question["answer"]
                    )


                    print(
                        "Explanation:",
                        question["explanation"]
                    )


            if mistakes_found == False:

                print() 
                print(
                    "Excellent! You made no mistakes."
                )


        # ========================================================
        # EXIT
        # ========================================================

        elif choice == "3":

            print()
            print(
                "Thank you for using ChemPrep Nigeria."
            )

            break


        # ========================================================
        # INVALID REVIEW OPTION
        # ========================================================

        else:

            print()
            print(
                "Invalid choice. Please choose 1, 2, or 3."
            )