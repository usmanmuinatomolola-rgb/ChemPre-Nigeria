from flask import Flask, request, redirect, session
from chemistry_app import questions
import time

app = Flask(__name__)
app.secret_key = "chemistry-secret-key"
student_answers = {}



@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ChemPrep Nigeria | JAMB Chemistry</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: Arial, sans-serif;
                background: #10182D;
                color: white;
                min-height: 100vh;
            }

            nav {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 22px 8%;
                border-bottom: 1px solid #26334D;
            }

            .logo {
                font-size: 25px;
                font-weight: bold;
                color: #60A5FA;
            }

            .logo span {
                color: white;
            }

            .nav-text {
                color: #A5B4FC;
                font-size: 13px;
                letter-spacing: 2px;
            }

            .hero {
                text-align: center;
                padding: 85px 20px 55px;
            }

            .tag {
                display: inline-block;
                background: #1E3A5F;
                color: #60A5FA;
                padding: 10px 18px;
                border-radius: 30px;
                font-size: 12px;
                margin-bottom: 25px;
            }

            .hero h1 {
                font-size: clamp(36px, 6vw, 58px);
                margin-bottom: 20px;
            }

            .hero h1 span {
                background: linear-gradient(
                    90deg, #60A5FA, #34D399, #C084FC
                );
                -webkit-background-clip: text;
                color: transparent;
            }

            .hero p {
                color: #AAB6CC;
                font-size: 17px;
                line-height: 1.7;
                max-width: 600px;
                margin: auto;
            }

            .cards {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 25px;
                max-width: 1100px;
                margin: 20px auto 80px;
                padding: 0 25px;
            }

            .card {
                padding: 32px 25px;
                border-radius: 18px;
                background: #19253D;
                border: 1px solid #2B3A55;
                transition: 0.3s;
            }

            .card:hover {
                transform: translateY(-8px);
                border-color: #60A5FA;
            }

            .icon {
                width: 55px;
                height: 55px;
                display: flex;
                align-items: center;
                justify-content: center;
                border-radius: 14px;
                font-size: 26px;
                margin-bottom: 25px;
            }

            .blue {
                background: #1E3A70;
            }

            .green {
                background: #145342;
            }

            .purple {
                background: #513078;
            }

            .card h2 {
                font-size: 23px;
                margin-bottom: 13px;
            }

            .card p {
                color: #AAB6CC;
                line-height: 1.7;
                font-size: 14px;
                min-height: 70px;
            }

            .card a {
                display: block;
                text-align: center;
                padding: 13px;
                margin-top: 25px;
                border-radius: 9px;
                color: white;
                text-decoration: none;
                font-weight: bold;
                transition: 0.3s;
            }

            .blue-btn {
                background: linear-gradient(90deg, #2563EB, #3B82F6);
            }

            .green-btn {
                background: linear-gradient(90deg, #059669, #10B981);
            }

            .purple-btn {
                background: linear-gradient(90deg, #9333EA, #A855F7);
            }

            .card a:hover {
                filter: brightness(1.15);
            }

            footer {
                text-align: center;
                padding: 25px;
                color: #718096;
                border-top: 1px solid #26334D;
                font-size: 13px;
            }

            @media (max-width: 750px) {
                .cards {
                    grid-template-columns: 1fr;
                    max-width: 450px;
                }

                .hero {
                    padding-top: 60px;
                }

                nav {
                    padding: 20px;
                }
            }
        </style>
    </head>

    <body>

        <nav>
            <div class="logo">⚗ Chem<span>Prep</span></div>
            <div class="nav-text">NIGERIA</div>
        </nav>

        <section class="hero">
            <div class="tag">YOUR JAMB CHEMISTRY PARTNER</div>

            <h1>Prepare. <span>Practice.</span><br>Improve.</h1>

            <p>
                Master Chemistry, build confidence and prepare
                for your JAMB examination with ChemPrep Nigeria.
            </p>
        </section>

        <section class="cards">

            <div class="card">
                <div class="icon blue">📚</div>
                <h2>Prepare</h2>
                <p>
                    Learn Chemistry concepts, understand
                    important topics and build a strong foundation.
                </p>
                <a href="/learn" class="blue-btn">
                    Learn Chemistry →
                </a>
            </div>

            <div class="card">
                <div class="icon green">🎯</div>
                <h2>Practice</h2>
                <p>
                    Test your knowledge with topic-based
                    questions and improve your understanding.
                </p>
                <a href="/practice" class="green-btn">
                    Practice by Topic →
                </a>
            </div>

            <div class="card">
                <div class="icon purple">🏆</div>
                <h2>Improve</h2>
                <p>
                    Challenge yourself with JAMB-style
                    Chemistry mock examinations.
                </p>
                <a href="/mock" class="purple-btn">
                    Start Mock Test →
                </a>
            </div>

        </section>

        <footer>
            © 2026 ChemPrep Nigeria. Learn. Practice. Succeed.
        </footer>

    </body>
    </html>
    """


@app.route("/learn")
def learn():
    return """
    <div style="
        min-height: 100vh;
        background: #10182D;
        color: white;
        padding: 30px 20px;
        font-family: Arial, sans-serif;
    ">

        <h1 style="text-align: center; font-size: 32px;">
            Learn Chemistry
        </h1>

        <p style="
            text-align: center;
            color: #CBD5E1;
            font-size: 17px;
            margin-bottom: 35px;
        ">
            Learn Chemistry concepts step by step before you practice.
        </p>

        <div style="max-width: 600px; margin: auto;">

            <a href="/learn/matter" style="
                display: block;
                background: #10B981;
                color: white;
                padding: 20px;
                margin: 15px 0;
                border-radius: 12px;
                text-decoration: none;
                font-size: 19px;
                font-weight: bold;
            ">
                📚 Matter
            </a>

            <a href="/learn/elements" style="
                display: block;
                background: #A855F7;
                color: white;
                padding: 20px;
                margin: 15px 0;
                border-radius: 12px;
                text-decoration: none;
                font-size: 19px;
                font-weight: bold;
            ">
                🧪 Elements
            </a>

            <a href="/learn/atomic-structure" style="
                display: block;
                background: #3B82F6;
                color: white;
                padding: 20px;
                margin: 15px 0;
                border-radius: 12px;
                text-decoration: none;
                font-size: 19px;
                font-weight: bold;
            ">
                ⚛️ Atomic Structure
            </a>

            <a href="/" style="
                display: inline-block;
                color: #93C5FD;
                margin-top: 25px;
                text-decoration: none;
            ">
                ← Back to Home
            </a>

        </div>
    </div>
    """


@app.route("/learn/matter")
def learn_matter():
    return """
    <div style="
        min-height: 100vh;
        background: #10182D;
        color: white;
        padding: 30px 20px;
        font-family: Arial, sans-serif;
    ">

    <div style="max-width: 850px; margin: auto;">

        <h1 style="text-align: center; font-size: 34px;">
            📚 Matter
        </h1>

        <p style="text-align: center; color: #CBD5E1; font-size: 17px; margin-bottom: 35px;">
            Learn the basic ideas about matter before practicing questions.
        </p>

        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #10B981;">1. What is Matter?</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                Matter is anything that has mass and occupies space.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                Examples of matter include water, air, stone, wood, iron and oxygen.
            </p>
        </div>

        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #A855F7;">2. States of Matter</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                The three common states of matter are:
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #10B981;">Solid</strong> — has a fixed shape and fixed volume.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #A855F7;">Liquid</strong> — has a fixed volume but takes the shape of its container.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #3B82F6;">Gas</strong> — has no fixed shape and no fixed volume.
            </p>
        </div>

        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #3B82F6;">3. Particle Arrangement</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                In a solid, particles are closely packed and can only vibrate around fixed positions.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                In a liquid, particles are close together but can move around each other.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                In a gas, particles are far apart and move freely.
            </p>
        </div>

        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #10B981;">4. Key Points to Remember</h2>

            <ul style="font-size: 17px; line-height: 2;">
                <li>Matter has mass and occupies space.</li>
                <li>Solids have fixed shape and fixed volume.</li>
                <li>Liquids have fixed volume but no fixed shape.</li>
                <li>Gases have neither fixed shape nor fixed volume.</li>
            </ul>
        </div>

        <div style="
            background: #263B35;
            padding: 20px;
            border-left: 5px solid #10B981;
            border-radius: 10px;
            margin-top: 25px;
        ">
            <h3 style="color: #34D399;">💡 JAMB Tip</h3>
            <p style="font-size: 17px; line-height: 1.7;">
                Always remember the difference between fixed shape and fixed volume.
            </p>
        </div>

        <div style="text-align: center; margin-top: 35px;">
            <a href="/learn" style="
                display: inline-block;
                background: #3B82F6;
                color: white;
                padding: 14px 25px;
                border-radius: 8px;
                text-decoration: none;
                font-weight: bold;
            ">
                ← Back to Learn
            </a>
        </div>

    </div>
    </div>
    """

@app.route("/learn/elements")
def learn_elements():
    return """
    <div style="
        min-height: 100vh;
        background: #10182D;
        color: white;
        padding: 30px 20px;
        font-family: Arial, sans-serif;
    ">

    <div style="max-width: 850px; margin: auto;">

        <h1 style="text-align: center; font-size: 34px;">
            🧪 Elements
        </h1>

        <p style="text-align: center; color: #CBD5E1; font-size: 17px; margin-bottom: 35px;">
            Understand chemical elements, their symbols and their uses.
        </p>

        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #10B981;">1. What is an Element?</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                An element is a pure substance made up of only one type of atom.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                Examples include oxygen, hydrogen, iron, gold and carbon.
            </p>
        </div>

        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #A855F7;">2. Chemical Symbols</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                Every chemical element has a symbol used to represent it.
            </p>

            <ul style="font-size: 17px; line-height: 2;">
                <li>Hydrogen — H</li>
                <li>Oxygen — O</li>
                <li>Carbon — C</li>
                <li>Sodium — Na</li>
                <li>Iron — Fe</li>
                <li>Gold — Au</li>
            </ul>

            <p style="font-size: 17px; line-height: 1.8;">
                The first letter of a chemical symbol is always capitalised. If there is a second letter, it is lowercase.
            </p>
        </div>

        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #3B82F6;">3. Elements and Compounds</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                An element contains one type of atom, while a compound contains two or more different elements chemically combined in a fixed proportion.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                Example of an element: Oxygen (O).
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                Example of a compound: Water (H₂O), which contains hydrogen and oxygen.
            </p>
        </div>

        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #10B981;">4. Uses of Some Elements</h2>

            <ul style="font-size: 17px; line-height: 2;">
                <li>Oxygen — supports respiration.</li>
                <li>Iron — used in construction and making steel.</li>
                <li>Gold — used in jewellery and electronics.</li>
                <li>Carbon — found in fuels and living things.</li>
                <li>Copper — used in electrical wiring.</li>
            </ul>
        </div>

        <div style="
            background: #263B35;
            padding: 20px;
            border-left: 5px solid #10B981;
            border-radius: 10px;
        ">
            <h3 style="color: #34D399;">💡 JAMB Tip</h3>
            <p style="font-size: 17px; line-height: 1.7;">
                Learn the names and symbols of common elements. Pay attention to symbols such as Na, Fe, Cu and Au.
            </p>
        </div>

        <div style="text-align: center; margin-top: 35px;">
            <a href="/learn" style="
                display: inline-block;
                background: #A855F7;
                color: white;
                padding: 14px 25px;
                border-radius: 8px;
                text-decoration: none;
                font-weight: bold;
            ">
                ← Back to Learn
            </a>
        </div>

    </div>
    </div>
    """


@app.route("/learn/atomic-structure")
def learn_atomic_structure():
    return """
    <div style="
        min-height: 100vh;
        background: #10182D;
        color: white;
        padding: 30px 20px;
        font-family: Arial, sans-serif;
    ">

    <div style="max-width: 850px; margin: auto;">

        <h1 style="text-align: center; font-size: 34px;">
            ⚛️ Atomic Structure
        </h1>

        <p style="text-align: center; color: #CBD5E1; font-size: 17px; margin-bottom: 35px;">
            Understand the structure of atoms and the particles inside them.
        </p>

        <!-- 1. WHAT IS AN ATOM -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #10B981;">1. What is an Atom?</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                An atom is the smallest unit of an element that retains the chemical properties of that element.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                Everything around us, including water, air, stones and living things, is made of atoms.
            </p>
        </div>

        <!-- 2. DEVELOPMENT OF ATOMIC THEORY -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">

            <h2 style="color: #A855F7;">2. Development of Atomic Theory</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                Scientists developed different models to explain the structure of the atom. Their discoveries helped us understand what atoms contain.
            </p>

            <h3 style="color: #10B981;">A. Dalton's Atomic Theory</h3>

            <p style="font-size: 17px; line-height: 1.8;">
                John Dalton proposed an important atomic theory in the early 19th century.
            </p>

            <ul style="font-size: 17px; line-height: 1.8;">
                <li>All ordinary matter is made up of atoms.</li>
                <li>Atoms of the same element were originally thought to be identical.</li>
                <li>Atoms of different elements are different.</li>
                <li>Atoms combine in simple whole-number ratios to form compounds.</li>
                <li>Atoms are rearranged during ordinary chemical reactions.</li>
                <li>Dalton believed atoms were indivisible, but later discoveries showed that atoms contain smaller particles.</li>
            </ul>

            <h4 style="color: #F59E0B; text-align: center;">Dalton's Solid Sphere Model</h4>

            <div style="background: white; padding: 20px; border-radius: 10px; text-align: center; margin: 20px 0;">

                <div style="width: 130px; height: 130px; background: radial-gradient(circle at 35% 30%, #94A3B8, #334155 65%, #0F172A); border-radius: 50%; margin: 20px auto; box-shadow: 5px 8px 12px #94A3B8;"></div>

                <p style="color: #334155; font-weight: bold;">
                    A solid, indivisible sphere
                </p>

                <p style="color: #475569; font-size: 14px;">
                    Dalton imagined an atom as a tiny solid ball with no internal structure.
                </p>

            </div>


            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #F59E0B;">Important:</strong> The discovery of isotopes showed that atoms of the same element can have different masses.
            </p>

        </div>
        
        <!-- B. J.J. THOMSON'S ATOMIC MODEL -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">

            <h3 style="color: #10B981;">B. J.J. Thomson's Atomic Model</h3>

            <p style="font-size: 17px; line-height: 1.8;">
                J.J. Thomson discovered the electron in 1897 through experiments using cathode rays.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                He proposed that an atom was a sphere of positive charge with negatively charged electrons embedded inside it.
            </p>

            <h3 style="color: #A855F7;">The Plum Pudding Model</h3>

            <p style="font-size: 17px; line-height: 1.8;">
                Thomson's model became known as the Plum Pudding Model because the electrons were believed to be scattered throughout a positively charged sphere, like pieces of fruit in a pudding.
            </p>

            <ul style="font-size: 17px; line-height: 1.8;">
                <li>The atom contains negatively charged electrons.</li>
                <li>The sphere has positive charge.</li>
                <li>The positive and negative charges balance, making the atom electrically neutral.</li>
            </ul>

            <h4 style="color: #F59E0B; text-align: center;">Thomson's Plum Pudding Model</h4>

            <div style="background: white; padding: 20px; border-radius: 10px; text-align: center; margin: 20px 0;">

                <div style="position: relative; width: 230px; height: 230px; border-radius: 50%; background: #FDE68A; border: 3px solid #D97706; margin: 20px auto;">

                    <span style="position: absolute; top: 15px; left: 100px; color: #B45309; font-size: 22px;">+</span>
                    <span style="position: absolute; top: 95px; left: 15px; color: #B45309; font-size: 22px;">+</span>
                    <span style="position: absolute; top: 95px; right: 15px; color: #B45309; font-size: 22px;">+</span>
                    <span style="position: absolute; bottom: 15px; left: 100px; color: #B45309; font-size: 22px;">+</span>

                    <span style="position: absolute; top: 45px; left: 55px; background: #2563EB; color: white; border-radius: 50%; width: 25px; height: 25px; line-height: 25px;">−</span>
                    <span style="position: absolute; top: 45px; right: 55px; background: #2563EB; color: white; border-radius: 50%; width: 25px; height: 25px; line-height: 25px;">−</span>
                    <span style="position: absolute; top: 100px; left: 100px; background: #2563EB; color: white; border-radius: 50%; width: 25px; height: 25px; line-height: 25px;">−</span>
                    <span style="position: absolute; bottom: 45px; left: 55px; background: #2563EB; color: white; border-radius: 50%; width: 25px; height: 25px; line-height: 25px;">−</span>
                    <span style="position: absolute; bottom: 45px; right: 55px; background: #2563EB; color: white; border-radius: 50%; width: 25px; height: 25px; line-height: 25px;">−</span>

                </div>

                <p style="color: #334155; font-weight: bold;">Positive sphere with embedded electrons</p>
                <p style="color: #475569; font-size: 14px;">
                    Yellow = positively charged sphere<br>
                    Blue circles = negatively charged electrons
                </p>
            </div>


            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #F59E0B;">Limitation:</strong> Thomson's model could not explain Rutherford's gold-foil experiment and the existence of a small, dense nucleus.
            </p>

            <div style="background: #263B35; padding: 15px; border-radius: 8px; margin-top: 15px;">
                <strong style="color: #34D399;">JAMB Reminder:</strong>
                <p style="line-height: 1.7;">
                    J.J. Thomson = Discovery of the electron = Plum Pudding Model.
                </p>
            </div>

        </div>
        
        <!-- C. RUTHERFORD'S ATOMIC MODEL -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">

            <h3 style="color: #10B981;">C. Rutherford's Atomic Model</h3>

            <p style="font-size: 17px; line-height: 1.8;">
                Ernest Rutherford proposed his atomic model in 1911 after studying the gold-foil experiment.
            </p>

            <h3 style="color: #A855F7;">The Gold-Foil Experiment</h3>

            <p style="font-size: 17px; line-height: 1.8;">
                Rutherford and his research team directed positively charged alpha particles at a very thin sheet of gold foil.
            </p>

            <div style="background: #10182D; padding: 15px; border-radius: 10px; margin: 20px 0; text-align: center;">

                <h3 style="color: #34D399;">Gold-Foil Experiment Diagram</h3>

                <img
                    src="https://upload.wikimedia.org/wikipedia/commons/5/5b/Geiger-Marsden_experiment.svg"
                    alt="Rutherford gold foil experiment"
                    style="width: 100%; max-width: 650px; background: white; border-radius: 8px; padding: 10px;"
                >

                <p style="color: #CBD5E1; font-size: 14px; line-height: 1.7;">
                    Most alpha particles pass through the foil, some are deflected, and a few bounce back.
                </p>
            </div>
 
            
            <h4 style="color: #F59E0B; text-align: center;">Rutherford's Gold-Foil Experiment</h4>
            <div style="background: white; padding: 20px; border-radius: 10px; margin: 20px 0;">

                <p style="color: #334155; text-align: center; font-weight: bold;">
                    What happened when alpha particles hit thin gold foil?
                </p>

                <div style="display: flex; align-items: center; gap: 8px; margin: 20px 0;">
                    <div style="color: #334155; font-size: 13px; font-weight: bold;">Alpha source</div>
                    <div style="color: #2563EB; font-size: 25px;">→</div>
                    <div style="background: #F59E0B; width: 12px; height: 100px; border-radius: 4px;"></div>
                    <div style="color: #334155; font-size: 13px;">Gold foil</div>
                </div>

                <div style="border-top: 1px solid #CBD5E1; padding-top: 15px;">

                    <div style="margin: 12px 0; color: #334155;">
                        <strong style="color: #10B981;">1. Most particles</strong>
                        <div style="font-size: 25px; color: #10B981;">→ → → →</div>
                        <small>Pass straight through.</small>
                    </div>

                    <div style="margin: 12px 0; color: #334155;">
                        <strong style="color: #2563EB;">2. Some particles</strong>
                        <div style="font-size: 25px; color: #2563EB;">↗ ↗</div>
                        <small>Are deflected.</small>
                    </div>

                    <div style="margin: 12px 0; color: #334155;">
                        <strong style="color: #EF4444;">3. Very few particles</strong>
                        <div style="font-size: 25px; color: #EF4444;">←</div>
                        <small>Bounce backwards.</small>
                    </div>

                </div>
            </div>

            <ul style="font-size: 17px; line-height: 1.8;">
                <li>Most alpha particles passed straight through.</li>
                <li>Some were deflected slightly.</li>
                <li>A very small number bounced back.</li>
            </ul>

            <h3 style="color: #3B82F6;">Rutherford's Conclusions</h3>

            <ul style="font-size: 17px; line-height: 1.8;">
                <li>Most of an atom is empty space.</li>
                <li>The atom has a very small, dense, positively charged nucleus.</li>
                <li>Nearly all the mass of an atom is concentrated in its nucleus.</li>
                <li>Electrons occupy the space around the nucleus.</li>
            </ul>

            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #F59E0B;">Limitation:</strong> Rutherford's model could not explain why electrons do not lose energy and fall into the nucleus.
            </p>

            <div style="background: #263B35; padding: 15px; border-radius: 8px; margin-top: 15px;">
                <strong style="color: #34D399;">JAMB Reminder:</strong>
                <p style="line-height: 1.7;">
                    Rutherford = Gold-foil experiment = Small, dense, positively charged nucleus.
                </p>
            </div>

        </div>
        
        <!-- D. BOHR'S ATOMIC MODEL -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">

            <h3 style="color: #10B981;">D. Niels Bohr's Atomic Model</h3>

            <p style="font-size: 17px; line-height: 1.8;">
                Niels Bohr proposed his atomic model in 1913. He improved Rutherford's model by explaining how electrons occupy specific energy levels around the nucleus.
            </p>

            <h3 style="color: #A855F7;">Main Ideas of Bohr's Model</h3>

            <ul style="font-size: 17px; line-height: 1.8;">
                <li>Electrons occupy specific energy levels called shells.</li>
                <li>Each allowed energy level has a definite energy.</li>
                <li>Electrons can absorb energy and move to a higher energy level.</li>
                <li>Electrons release energy when they move to a lower energy level.</li>
                <li>Electrons do not normally exist between the allowed energy levels in this model.</li>
            </ul>

            
<h3 style="color: #3B82F6;">Bohr's Atomic Model Diagram</h3>

<div style="background: white; padding: 20px; border-radius: 10px; margin: 20px 0; text-align: center;">

    <div style="position: relative; width: 280px; height: 280px; margin: 20px auto;">

        <!-- Outer electron shell -->
        <div style="position: absolute; width: 240px; height: 240px; border: 3px solid #10B981; border-radius: 50%; top: 20px; left: 20px;"></div>

        <!-- Inner electron shell -->
        <div style="position: absolute; width: 130px; height: 130px; border: 3px solid #3B82F6; border-radius: 50%; top: 75px; left: 75px;"></div>

        <!-- Nucleus -->
        <div style="position: absolute; width: 55px; height: 55px; background: #EF4444; border-radius: 50%; top: 112px; left: 112px; display: flex; align-items: center; justify-content: center; color: white; font-size: 12px; font-weight: bold;">
            Nucleus
        </div>

        <!-- Electrons -->
        <div style="position: absolute; width: 16px; height: 16px; background: #2563EB; border-radius: 50%; top: 137px; left: 72px;"></div>
        <div style="position: absolute; width: 16px; height: 16px; background: #2563EB; border-radius: 50%; top: 137px; left: 192px;"></div>

        <div style="position: absolute; width: 16px; height: 16px; background: #10B981; border-radius: 50%; top: 12px; left: 132px;"></div>
        <div style="position: absolute; width: 16px; height: 16px; background: #10B981; border-radius: 50%; top: 252px; left: 132px;"></div>
        <div style="position: absolute; width: 16px; height: 16px; background: #10B981; border-radius: 50%; top: 132px; left: 12px;"></div>
        <div style="position: absolute; width: 16px; height: 16px; background: #10B981; border-radius: 50%; top: 132px; left: 252px;"></div>

    </div>

    <p style="color: #334155; font-size: 14px;">
        <strong style="color: #2563EB;">Blue:</strong> First electron shell
        <br>
        <strong style="color: #10B981;">Green:</strong> Second electron shell
        <br>
        <strong style="color: #EF4444;">Red:</strong> Nucleus
    </p>

</div>


            <p style="font-size: 17px; line-height: 1.8;">
                When an electron absorbs energy, it can move from a lower energy level to a higher one. When it returns to a lower level, it releases energy, often as light.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #34D399;">JAMB Reminder:</strong>
                Bohr = Electrons occupy fixed, allowed energy levels around the nucleus.
            </p>

        </div>

        <!-- 3. SUBATOMIC PARTICLES -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #A855F7;">3. The Three Subatomic Particles</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                Atoms contain three main subatomic particles:
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #10B981;">Proton (+)</strong> — has a positive charge and is found in the nucleus.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #3B82F6;">Neutron (0)</strong> — has no electrical charge and is found in the nucleus.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                <strong style="color: #F59E0B;">Electron (−)</strong> — has a negative charge and occupies regions around the nucleus.
            </p>
        </div>

        <!-- 4. ATOMIC NUMBER -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #3B82F6;">4. Atomic Number</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                Atomic number is the number of protons in the nucleus of an atom.
            </p>

            <p style="font-size: 20px; color: #60A5FA; font-weight: bold;">
                Atomic number = Number of protons
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                Example: Sodium has 11 protons, so its atomic number is 11.
            </p>
        </div>

        <!-- 5. MASS NUMBER -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #A855F7;">5. Mass Number</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                Mass number is the total number of protons and neutrons in the nucleus.
            </p>

            <p style="font-size: 20px; color: #C084FC; font-weight: bold;">
                Mass number = Protons + Neutrons
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                Example: An atom has 11 protons and 12 neutrons.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                Mass number = 11 + 12 = 23.
            </p>
        </div>

        <!-- 6. ELECTRONIC ARRANGEMENT -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #10B981;">6. Electronic Arrangement</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                Electrons occupy energy levels around the nucleus. For the first 20 elements, the basic shell arrangement is commonly written using 2, 8, 8, 2.
            </p>

            <ul style="font-size: 17px; line-height: 2;">
                <li>Hydrogen — 1</li>
                <li>Helium — 2</li>
                <li>Lithium — 2,1</li>
                <li>Carbon — 2,4</li>
                <li>Oxygen — 2,6</li>
                <li>Sodium — 2,8,1</li>
                <li>Calcium — 2,8,8,2</li>
            </ul>
        </div>

        <!-- 7. ISOTOPES -->
        <div style="background: #1E293B; padding: 22px; border-radius: 12px; margin-bottom: 20px;">
            <h2 style="color: #3B82F6;">7. Isotopes</h2>

            <p style="font-size: 17px; line-height: 1.8;">
                Isotopes are atoms of the same element that have the same number of protons but different numbers of neutrons.
            </p>

            <p style="font-size: 17px; line-height: 1.8;">
                Example: Carbon-12 and Carbon-14 both have 6 protons, but they have different numbers of neutrons.
            </p>
        </div>

        <!-- JAMB TIP -->
        <div style="
            background: #263B35;
            padding: 20px;
            border-left: 5px solid #10B981;
            border-radius: 10px;
        ">
            <h3 style="color: #34D399;">💡 JAMB Tip</h3>

            <p style="font-size: 17px; line-height: 1.7;">
                Remember these facts: atomic number = protons; mass number = protons + neutrons; in a neutral atom, electrons = protons.
            </p>
        </div>

        <!-- BACK BUTTON -->
        <div style="text-align: center; margin-top: 35px;">
            <a href="/learn" style="
                display: inline-block;
                background: #3B82F6;
                color: white;
                padding: 14px 25px;
                border-radius: 8px;
                text-decoration: none;
                font-weight: bold;
            ">
                ← Back to Learn
            </a>
        </div>

    </div>
    </div>
    """



@app.route("/practice")
def practice():
    return """
    <h1>Practice by Topic</h1>

    <p>Choose a Chemistry topic to practice.</p>

    <p>Matter</p>
    <p>Elements</p>
    <p>Atomic Structure</p>
    """
@app.route("/mock")
def mock():
    return """
    <h1>JAMB Chemistry Mock</h1>

    <p>40 Chemistry questions</p>
    <p>Time: 40 minutes</p>

    <a href="/start-exam">Start Exam</a>
    """

@app.route("/start-exam")
def start_exam():
    student_answers.clear()

    session["exam_start_time"] = time.time()

    return redirect("/exam/1")


@app.route("/exam/<int:question_number>", methods=["GET", "POST"])
def exam(question_number):

    answer = request.form.get("answer")
    submitted_question = request.form.get("question_number")
    goto_question = request.form.get("goto_question")

    if answer and submitted_question:
        student_answers[int(submitted_question)] = answer
    if goto_question:
        return redirect("/exam/" + goto_question)

    if question_number > 40:
        return "Exam finished"

    question = questions[question_number - 1]

    selected_answer = student_answers.get(question_number)
    answered_count = len(student_answers)
    progress_percentage = (answered_count / 40) * 100
    elapsed_time = time.time() - session["exam_start_time"]

    remaining_time = (40 * 60) - elapsed_time

    if remaining_time <= 0:
        return redirect("/submit")

    question_links = ""

    for number in range(1, 41):

        if number == question_number:
            question_links += f'<button type="submit" name="goto_question" value="{number}" style="padding: 10px 14px; margin: 3px; font-weight: bold; border: 1px solid #999;"><strong>{number} •</strong></button> '
        elif number in student_answers:
            question_links += f'<button type="submit" name="goto_question" value="{number}" style="padding: 10px 14px; margin: 3px; font-weight: bold; border: 1px solid #999; font-size: 16px;">{number} ✓</button> '

        else:
            question_links += f'<button type="submit" name="goto_question" value="{number}" style="padding: 10px 14px; margin: 3px; border: 1px solid #999; font-size: 16px;">{number}</button> '
        
    if question_number == 40:
        button = "Submit Exam"
    else:
        button = "Next"
    if question_number == 40:
        next_page = "/submit"
    else:
        next_page = "/exam/" + str(question_number + 1)
    if question_number > 1:
        previous_page = "/exam/" + str(question_number - 1)
    else:
        previous_page = "/exam/1"

    return """
    <div style="max-width: 1200px; width: 100%; box-sizing: border-box; margin: 0 auto; padding: 12px 20px;">
        <h1 style="text-align: center; font-size: 28px; margin-bottom: 15px;">
            JAMB Chemistry Mock
        </h1>

        <form action="{}" method="POST">
            <div style="display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start;">

                <!-- LEFT COLUMN: QUESTION AND ANSWERS -->
                <div style="flex: 1 1 450px; min-width: 0;">

                    <h2 style="text-align: center; margin-bottom: 8px; font-size: 19px;">
                        Question {} of 40
                    </h2>

                    <div style="border: 2px solid black; padding: 4px; margin: 5px 0 12px 0; text-align: center; border-radius: 6px;">
                        <h3 id="timer" style="font-size: 21px; font-weight: bold; margin: 0; padding: 2px;">
                            ⏱ Time Remaining
                        </h3>
                    </div>

                    <div style="border: 1px solid #ccc; padding: 10px 14px; margin: 8px 0 12px 0; border-radius: 6px;">
                        <h3 style="margin: 0; font-size: 20px; line-height: 1.5;">
                            {}
                        </h3>
                    </div>

                    <input type="hidden" name="question_number" value="{}">

                    <div style="margin: 10px 0;">
                        <label style="font-size: 17px; display: inline-block; padding: 4px 6px; line-height: 1.5;">
                            <input type="radio" name="answer" value="A" style="margin-right: 8px;" {}>
                            {}
                        </label>
                    </div>

                    <div style="margin: 10px 0;">
                        <label style="font-size: 17px; display: inline-block; padding: 4px 6px; line-height: 1.5;">
                            <input type="radio" name="answer" value="B" style="margin-right: 8px;" {}>
                            {}
                        </label>
                    </div>

                    <div style="margin: 10px 0;">
                        <label style="font-size: 17px; display: inline-block; padding: 4px 6px; line-height: 1.5;">
                            <input type="radio" name="answer" value="C" style="margin-right: 8px;" {}>
                            {}
                        </label>
                    </div>

                    <div style="margin: 10px 0 15px 0;">
                        <label style="font-size: 17px; display: inline-block; padding: 4px 6px; line-height: 1.5;">
                            <input type="radio" name="answer" value="D" style="margin-right: 8px;" {}>
                            {}
                        </label>
                    </div>

                    <div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 12px;">
                        <a href="{}" style="display: inline-block; padding: 10px 16px; border: 1px solid #999; border-radius: 6px; text-align: center; background-color: #f5f5f5; font-size: 16px; font-weight: bold; text-decoration: none; color: black;">
                            Previous
                        </a>

                        <button type="submit" style="padding: 10px 20px; border: 1px solid #999; border-radius: 6px; background-color: #f5f5f5; font-size: 16px; font-weight: bold;">
                            {}
                        </button>
                    </div>

                </div>

                <!-- RIGHT COLUMN: NAVIGATION AND PROGRESS -->
                <div style="flex: 0 1 260px; min-width: 230px;">

                    <h3 style="margin: 0 0 10px 0; font-size: 17px;">
                        Question Navigation
                    </h3>

                    <p style="font-size: 14px; margin: 0 0 6px 0;">
                        <strong>Exam Progress:</strong>
                        {}/40 questions answered
                    </p>

                    <div style="height: 8px; background-color: #e5e5e5; border-radius: 5px; overflow: hidden; margin-bottom: 12px;">
                        <div style="height: 100%; width: {}%; background-color: #4caf50; border-radius: 5px;"></div>
                    </div>

                    <div style="border: 1px solid #999; padding: 6px; border-radius: 6px; max-height: 220px; overflow-y: auto; display: flex; flex-wrap: wrap; align-content: flex-start; gap: 3px;">
                        {}
                    </div>

                    <p style="font-size: 13px; line-height: 1.7; margin-top: 10px;">
                        <strong>•</strong> Current<br>
                        <strong>✓</strong> Answered<br>
                        No symbol = Not answered
                    </p>

                </div>

            </div>
        </form>
    </div>

    <script>
        let timeLeft = Math.floor({});

        let timer = setInterval(function() {{

            if (timeLeft <= 0) {{
                clearInterval(timer);
                timeLeft = 0;

                document.getElementById("timer").innerHTML = "0:00";

                let form = document.querySelector("form");
                form.action = "/submit";
                form.submit();

                return;
            }}

            let minutes = Math.floor(timeLeft / 60);
            let seconds = timeLeft % 60;

            document.getElementById("timer").innerHTML =
                minutes + ":" + (seconds < 10 ? "0" : "") + seconds;

            timeLeft--;

        }}, 1000);
    </script>
    """.format(
        next_page,
        question_number,
        question["question"],
        question_number,
        "checked" if selected_answer == "A" else "",
        question["options"][0],
        "checked" if selected_answer == "B" else "",
        question["options"][1],
        "checked" if selected_answer == "C" else "",
        question["options"][2],
        "checked" if selected_answer == "D" else "",
        question["options"][3],
        previous_page,
        button,
        answered_count,
        progress_percentage,
        question_links,
        remaining_time
    ) 
   
@app.route("/submit", methods=["POST"])
def submit():

    answer = request.form.get("answer")
    submitted_question = request.form.get("question_number")
    goto_question = request.form.get("goto_question")

    if answer and submitted_question:
        student_answers[int(submitted_question)] = answer

    if goto_question:
        return redirect("/exam/" + goto_question)

    print("Final saved answers:", student_answers)

    score = 0
    percentage = 0
    review = []
    

    for question_number in range(1, 41):

        answer = student_answers.get(question_number)
        correct_answer = questions[question_number - 1]["answer"]

        if answer == correct_answer:
            score += 1

        review.append({
            "question": questions[question_number - 1]["question"],
            "number": question_number,
            "student_answer": answer if answer else "Not answered",
            "correct_answer": correct_answer,
            "explanation": questions[question_number - 1]["explanation"]
        })
    

    percentage = (score / 40) * 100
    answered = len(student_answers)
    not_answered = 40 - answered
    session["score"] = score
    session["percentage"] = percentage
    session["answered"] = answered
    session["not_answered"] = not_answered

    review_html = ""

    for item in sorted(review, key=lambda x: x["number"]):

        review_html += f"""
        <hr>
        <p><strong>Question {item["number"]}:</strong> {item["question"]}</p>
        <p>Your answer: {item["student_answer"]}</p>
        <p>Correct answer: {item["correct_answer"]}</p>
        <p>Explanation: {item["explanation"]}</p>
        """
    return redirect("/result")
@app.route("/review")
def review():

    review_filter = request.args.get("filter", "all")
    selected_question = request.args.get("question_number")

    review_html = ""

    correct_count = 0
    wrong_count = 0
    unanswered_count = 0

    for question_number in range(1, 41):

        question = questions[question_number - 1]

        student_answer = student_answers.get(question_number)
        answer_letters = {
            "A": question["options"][0],
            "B": question["options"][1],
            "C": question["options"][2],
            "D": question["options"][3]
        }
        correct_answer_text = question["answer"] + " — " + answer_letters[question["answer"]]

        if review_filter == "wrong" and (not student_answer or student_answer == question["answer"]):
            continue
        

        if review_filter == "unanswered" and student_answer:
            continue

        if selected_question and question_number != int(selected_question):
            continue

        if student_answer:
            student_answer = student_answer + " — " + answer_letters[student_answer]
        else:
            student_answer = "Not answered"
        if student_answers.get(question_number) == question["answer"]:
            answer_status = "Correct ✓"
            correct_count += 1
        elif student_answers.get(question_number):
            answer_status = "Wrong ✗"
            wrong_count += 1
        else:
            answer_status = "Not answered"
            unanswered_count += 1

        review_html += f"""
        <hr style="margin: 30px 0; border: 0; border-top: 1px solid #ccc;">

        <h3 style="font-size: 21px; margin-bottom: 12px; font-weight: bold;">
            Question {question_number}

        </h3>
        <p style="font-size: 14px; margin: 0 0 12px 0; color: #666;">
            <strong style="font-size: 14px;">Topic:</strong>
            <span style="display: inline-block; padding: 4px 9px; margin-left: 4px; border: 1px solid #bbb; border-radius: 5px; background-color: #f5f5f5;">
                {question["topic"]}
            </span>
        </p>
        <p style="font-size: 18px; line-height: 1.7; margin: 8px 0 18px 0;">
            {question["question"]}
        </p>

        <p style="font-size: 16px; margin: 8px 0; line-height: 1.7;">
            <strong>Your answer:</strong> {student_answer}
            <br>
            <strong style="font-size: 17px;">Status:</strong>
            <strong style="font-size: 17px; color: {'green' if answer_status == 'Correct ✓' else 'red' if answer_status == 'Wrong ✗' else '#777'};">
                {answer_status}
            </strong>
        </p>

        <p style="font-size: 16px; margin: 10px 0; line-height: 1.7;">
            <strong style="color: green;">Correct answer:</strong> {correct_answer_text}
        </p>

        <p style="font-size: 16px; line-height: 1.7; margin: 14px 0 25px 0; padding: 15px; background-color: #f7f7f7; border-left: 4px solid #999;">
            <strong style="font-size: 17px;">Explanation:</strong> {question["explanation"]}
        </p>
        """

    return f"""
    <div style="max-width: 850px; margin: 0 auto; padding: 30px;">

        <h1 style="text-align: center; font-size: 30px; margin-bottom: 10px;">
            Review Your Answers
        </h1>

        <p style="text-align: center; font-size: 16px; margin: 0 0 25px 0;">
            <strong style="color: green;">Correct:</strong> {correct_count}
            &nbsp;&nbsp;|&nbsp;&nbsp;
            <strong style="color: red;">Wrong:</strong> {wrong_count}
            &nbsp;&nbsp;|&nbsp;&nbsp;
            <strong style="color: #777;">Unanswered:</strong> {unanswered_count}
        </p>
        <p style="text-align: center; font-size: 14px; margin: -15px 0 25px 0;">
            Total Questions: 40
        </p>
        <div style="text-align: center; margin-bottom: 25px;">

            <a href="/review" style="display: inline-block; padding: 11px 20px; border: 1px solid #999; border-radius: 6px; text-decoration: none; font-size: 16px; font-weight: bold; background-color: #e8f0fe;">
                All Questions
            </a>
            <a href="/review?filter=wrong" style="display: inline-block; padding: 11px 20px; margin-left: 8px; border: 1px solid #999; border-radius: 6px; text-decoration: none; font-size: 16px; font-weight: bold; background-color: #f5f5f5;">
                Wrong Answers
            </a>
            <a href="/review?filter=unanswered" style="display: inline-block; padding: 11px 20px; margin-left: 8px; border: 1px solid #999; border-radius: 6px; text-decoration: none; font-size: 16px; font-weight: bold; background-color: #f5f5f5;">
                Unanswered
            </a>

        </div>
        <form method="GET" action="/review" style="text-align: center; margin-bottom: 25px;">

            <label for="question_number" style="font-size: 17px; font-weight: bold; margin-right: 4px;">
                Jump to Question:
            </label>

            <select name="question_number" id="question_number" style="padding: 9px 12px; margin-left: 8px; font-size: 16px; border: 1px solid #999; border-radius: 6px;">
                <option value="">Select</option>
                {''.join(f'<option value="{number}">Question {number}</option>' for number in range(1, 41))}
            </select>

            <button type="submit" style="padding: 10px 20px; margin-left: 8px; font-size: 16px; font-weight: bold; border: 1px solid #777; border-radius: 6px; background-color: #e8f0fe;">
                Go
            </button>

        </form>

        {review_html}

        <hr>

        <a href="/start-exam" style="display: inline-block; padding: 13px 26px; border: 1px solid #777; border-radius: 6px; text-decoration: none; font-size: 16px; font-weight: bold; background-color: #e8f0fe;">
            Start New Exam
        </a>
        <a href="/result" style="display: inline-block; padding: 13px 26px; margin-right: 8px; border: 1px solid #777; border-radius: 6px; text-decoration: none; font-size: 16px; font-weight: bold; background-color: #f5f5f5;">
            Back to Result
        </a>

    </div>
    """
@app.route("/topics")
def topics():

    topics = []

    for question in questions:
        if question["topic"] not in topics:
            topics.append(question["topic"])

    topic_links = ""

    for topic in topics:
        topic_links += f"""
        <div style="margin: 10px 0;">
            <a href="/study/{topic}" style="display: block; padding: 15px; border: 1px solid #ccc; border-radius: 8px; text-decoration: none; font-size: 17px; font-weight: bold; background-color: #f5f5f5;">
                {topic}
            </a>
        </div>
        """

    return f"""
    <div style="max-width: 850px; margin: 0 auto; padding: 30px;">

        <h1 style="text-align: center; font-size: 30px; margin-bottom: 10px;">
            Chemistry Topics
        </h1>

        <p style="text-align: center; font-size: 16px; margin-bottom: 30px;">
            Choose a topic to study.
        </p>

        {topic_links}

    </div>
    """

@app.route("/result")
def result():

    score = session.get("score", 0)
    percentage = round(session.get("percentage", 0))
    answered = session.get("answered", 0)
    not_answered = session.get("not_answered",40)
    if percentage >= 80:
        performance_message = "Excellent! You have a strong understanding. 🎉"
    elif percentage >= 60:
        performance_message = "Very good! Keep improving. 👍"
    elif percentage >= 40:
        performance_message = "Good effort! More practice will help. 📚"
    else:
        performance_message = "Keep practicing. You can improve! 💪"

    return f"""
    <div style="max-width: 850px; margin: 0 auto; padding: 27px;">

        <h1 style="text-align: center; font-size: 30px; margin-bottom: 20px;">
            🎉 Exam Submitted!
        </h1>

        <div style="border: 1px solid #ddd; padding: 30px; margin: 20px 0; border-radius: 10px; background-color: #fafafa;">

            <h2 style="text-align: center; font-size: 24px; margin-bottom: 15px;">
                Your Result
            </h2>

            <div style="text-align: center; margin: 20px 0;">
                <p style="font-size: 17px; margin: 0 0 5px 0;">
                    <strong>YOUR SCORE</strong>
                </p>

                <p style="font-size: 40px; font-weight: bold; margin: 5px 0;">
                    {score} / 40
                </p>
            </div>

            <p style="text-align: center; font-size: 28px; margin: 10px 0 20px 0;">
                <strong>Percentage:</strong>
                <strong style="font-size: 30px;">{percentage}%</strong>  
            </p>
            <p style="text-align: center; font-size: 19px; margin: 8px 0 25px 0; padding: 12px; background-color: #f0f0f0; border-radius: 6px;">
                <strong>{performance_message}</strong>
            </p>

            <div style="text-align: center; margin: 20px 0; padding: 12px; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;">
                <p style="font-size: 16px; margin: 8px 0;">
                    <strong>Answered:</strong> <strong style="font-size: 19px;">{answered}</strong>
                </p>

                <p style="font-size: 16px; margin: 8px 0;">
                    <strong>Not answered:</strong> <strong style="font-size: 19px;">{not_answered}</strong>
                </p>

            </div>

        <div style="text-align: center; margin-top: 25px;">

            <a href="/review" style="display: inline-block; padding: 13px 26px; margin-right: 8px; border: 1px solid #777; border-radius: 6px; text-decoration: none; font-size: 16px; font-weight: bold; background-color: #e8f0fe;">
                Review Answers
            </a>

            <a href="/start-exam" style="display: inline-block; padding: 13px 26px; border: 1px solid #777; border-radius: 6px; text-decoration: none; font-size: 16px; font-weight: bold; background-color: #f5f5f5;">
                Start New Exam
            </a>

        </div>

    </div>
    """

if __name__ == "__main__":
        app.run(debug=True)