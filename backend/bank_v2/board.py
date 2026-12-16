"""Board-exam style written (subjective) questions with model answers, Class 10 and Class 12.

Rows: (subject, class, chapter, marks, question, model answer). The model answer is shown to the
teacher while marking and to the student after the result."""
EXAM, SUBJECT, CODE, SUBJECTIVE = "Board", None, "board", True

M, P, C, B = "Mathematics", "Physics", "Chemistry", "Biology"

QS = [
    # ======================= Class 10 — Science (Physics) =======================
    (P, "10", "Electricity", 3,
     "State Ohm's law. A wire of resistance 20 Ω is connected across a 6 V battery. Calculate (a) the current in the wire and (b) the heat produced in it in 5 minutes.",
     "Ohm's law: at constant temperature, the current through a conductor is directly proportional to the potential difference across its ends, V = IR.\n"
     "(a) I = V/R = 6/20 = 0.3 A.\n"
     "(b) H = I²Rt = (0.3)² × 20 × 300 s = 540 J."),
    (P, "10", "Light - Reflection and Refraction", 3,
     "An object is placed 30 cm in front of a concave mirror of focal length 20 cm. Find the position, nature and magnification of the image.",
     "Sign convention: u = −30 cm, f = −20 cm.\n"
     "Mirror formula: 1/v + 1/u = 1/f, so 1/v = −1/20 + 1/30 = −1/60 and v = −60 cm.\n"
     "The image is formed 60 cm in front of the mirror; it is real and inverted.\n"
     "Magnification m = −v/u = −(−60)/(−30) = −2, so the image is twice the size of the object."),
    (P, "10", "The Human Eye and the Colourful World", 2,
     "What is myopia? State one cause of it and how it is corrected.",
     "Myopia (short-sightedness) is a defect in which a person sees nearby objects clearly but cannot see distant objects distinctly; the image of a distant object is formed in front of the retina.\n"
     "Cause: excessive curvature of the eye lens, or elongation of the eyeball.\n"
     "Correction: a concave (diverging) lens of suitable power, which shifts the image back onto the retina."),
    (P, "10", "Magnetic Effects of Electric Current", 3,
     "(a) Give two reasons why household appliances are connected in parallel and not in series. (b) What is the function of an electric fuse, and how does it work?",
     "(a) In parallel (any two): each appliance gets the full mains voltage; each can be switched on or off independently; if one appliance fails the others keep working; each draws the current it needs.\n"
     "(b) A fuse protects the circuit and appliances from damage due to overloading or short-circuiting. It is a wire of low melting point connected in series with the live wire. When the current exceeds the safe value, the wire heats up (Joule heating), melts and breaks the circuit."),
    # ======================= Class 10 — Science (Chemistry) =======================
    (C, "10", "Chemical Reactions and Equations", 2,
     "Why should a chemical equation be balanced? Balance the equation: Al + CuCl₂ → AlCl₃ + Cu.",
     "A chemical equation is balanced so that the number of atoms of each element is the same on both sides, in keeping with the law of conservation of mass (mass can neither be created nor destroyed in a chemical reaction).\n"
     "Balanced equation: 2Al + 3CuCl₂ → 2AlCl₃ + 3Cu."),
    (C, "10", "Acids, Bases and Salts", 3,
     "What is baking soda chemically? Write the equation for the reaction that takes place when it is heated, and give two of its uses.",
     "Baking soda is sodium hydrogencarbonate, NaHCO₃.\n"
     "On heating: 2NaHCO₃ → Na₂CO₃ + H₂O + CO₂.\n"
     "Uses (any two): as an ingredient of baking powder (the CO₂ makes cakes and bread rise); as an antacid to neutralise excess acid in the stomach; in soda-acid fire extinguishers."),
    (C, "10", "Metals and Non-metals", 3,
     "Give reasons: (a) ionic compounds have high melting points; (b) ionic compounds conduct electricity in the molten state but not in the solid state; (c) sodium is kept under kerosene.",
     "(a) The oppositely charged ions are held by strong electrostatic forces of attraction, and a large amount of energy is needed to overcome them.\n"
     "(b) In the solid the ions are fixed in a rigid structure and cannot move. In the molten state the ions are free to move and carry the current.\n"
     "(c) Sodium is very reactive; it reacts vigorously with oxygen and moisture in the air and may catch fire. It does not react with kerosene, which keeps air away."),
    (C, "10", "Carbon and its Compounds", 3,
     "What is a soap? Explain how soap removes oily dirt from clothes.",
     "A soap is the sodium or potassium salt of a long-chain carboxylic (fatty) acid.\n"
     "A soap molecule has two ends: a long hydrocarbon tail that is hydrophobic (dissolves in oil) and an ionic head that is hydrophilic (dissolves in water).\n"
     "In water the molecules form clusters called micelles around an oily dirt particle, with the tails in the oil and the heads facing the water. The dirt is thus held in the micelle as an emulsion, and is washed away when the cloth is rinsed with water."),
    # ======================= Class 10 — Science (Biology) =======================
    (B, "10", "Life Processes", 3,
     "List the events that take place during photosynthesis and write the overall chemical equation for the process.",
     "Events: (i) absorption of light energy by chlorophyll; (ii) conversion of light energy into chemical energy and splitting of water molecules into hydrogen and oxygen; (iii) reduction of carbon dioxide to carbohydrates.\n"
     "Equation: 6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O, in the presence of sunlight and chlorophyll."),
    (B, "10", "Life Processes", 3,
     "What is double circulation of blood in human beings? Why is it necessary?",
     "In one complete cycle the blood passes through the heart twice. Deoxygenated blood from the body enters the right side of the heart and is pumped to the lungs (pulmonary circulation); oxygenated blood returns from the lungs to the left side of the heart and is pumped to the rest of the body (systemic circulation).\n"
     "Necessity: it keeps oxygenated and deoxygenated blood separate, giving a highly efficient supply of oxygen. Birds and mammals need this because they use a large amount of energy to maintain a constant body temperature."),
    (B, "10", "Control and Coordination", 2,
     "What is a reflex action? Name, in order, the parts of a reflex arc.",
     "A reflex action is a sudden, automatic response to a stimulus that does not involve conscious thought, e.g. pulling the hand away on touching a hot object.\n"
     "Reflex arc: receptor → sensory neuron → relay neuron in the spinal cord → motor neuron → effector (muscle or gland)."),
    (B, "10", "Heredity", 3,
     "How did Mendel's experiments with pea plants show that traits may be dominant or recessive?",
     "Mendel crossed pure tall pea plants (TT) with pure short plants (tt). All the F₁ plants (Tt) were tall; no plant was short or of medium height.\n"
     "When the F₁ plants were self-pollinated, the F₂ generation had tall and short plants in the ratio 3 : 1.\n"
     "The reappearance of shortness shows that the F₁ plants carried the factor for shortness although it was not expressed. So tallness is the dominant trait and shortness is the recessive trait."),
    # ======================= Class 10 — Mathematics =======================
    (M, "10", "Real Numbers", 3,
     "Prove that $\\sqrt2$ is an irrational number.",
     "Suppose $\\sqrt2$ is rational. Then $\\sqrt2 = \\dfrac ab$, where a and b are co-prime integers and $b \\ne 0$.\n"
     "Squaring, $a^2 = 2b^2$, so 2 divides $a^2$ and therefore 2 divides a. Let a = 2c.\n"
     "Then $4c^2 = 2b^2$, i.e. $b^2 = 2c^2$, so 2 divides b as well.\n"
     "Thus a and b have the common factor 2, which contradicts the fact that they are co-prime. Hence $\\sqrt2$ is irrational."),
    (M, "10", "Polynomials", 2,
     "Find the zeros of the polynomial $x^2 - 2x - 8$ and verify the relationship between the zeros and the coefficients.",
     "$x^2 - 2x - 8 = (x - 4)(x + 2)$, so the zeros are 4 and −2.\n"
     "Sum of zeros = 4 + (−2) = 2 = −(coefficient of x)/(coefficient of x²) = −(−2)/1.\n"
     "Product of zeros = 4 × (−2) = −8 = (constant term)/(coefficient of x²) = −8/1."),
    (M, "10", "Pair of Linear Equations in Two Variables", 3,
     "Solve the pair of equations: 2x + 3y = 11 and 2x − 4y = −24.",
     "Subtracting the second equation from the first: 7y = 35, so y = 5.\n"
     "Substituting in the first equation: 2x + 15 = 11, so x = −2.\n"
     "Solution: x = −2, y = 5. (Check: 2(−2) − 4(5) = −24.)"),
    (M, "10", "Quadratic Equations", 3,
     "Find the roots of the equation $2x^2 - 7x + 3 = 0$ using the quadratic formula.",
     "Here a = 2, b = −7, c = 3. Discriminant $D = b^2 - 4ac = 49 - 24 = 25$.\n"
     "$x = \\dfrac{-b \\pm \\sqrt D}{2a} = \\dfrac{7 \\pm 5}{4}$.\n"
     "So $x = 3$ or $x = \\dfrac12$."),
    (M, "10", "Arithmetic Progressions", 3,
     "How many terms of the AP 24, 21, 18, … must be taken so that their sum is 78?",
     "a = 24, d = −3. $S_n = \\dfrac n2[2a + (n-1)d] = \\dfrac n2[48 - 3(n-1)] = 78$.\n"
     "So $n(51 - 3n) = 156$, i.e. $n^2 - 17n + 52 = 0$, which gives $(n - 4)(n - 13) = 0$.\n"
     "n = 4 or n = 13. Both are valid: the sum of the 5th to the 13th terms is zero, because the later terms are negative."),
    (M, "10", "Circles", 3,
     "Prove that the lengths of the two tangents drawn from an external point to a circle are equal.",
     "Let PQ and PR be the tangents from an external point P to a circle with centre O. Join OP, OQ and OR.\n"
     "∠OQP = ∠ORP = 90° (a tangent is perpendicular to the radius through the point of contact).\n"
     "In right triangles OQP and ORP: OQ = OR (radii) and OP = OP (common).\n"
     "So ΔOQP ≅ ΔORP by the RHS rule, and hence PQ = PR (CPCT)."),
    (M, "10", "Some Applications of Trigonometry", 3,
     "From the top of a building 7 m high, the angle of elevation of the top of a tower is 60° and the angle of depression of its foot is 45°. Find the height of the tower.",
     "Let the horizontal distance between the building and the tower be d.\n"
     "From the angle of depression: tan 45° = 7/d, so d = 7 m.\n"
     "Let the tower rise h above the top of the building: tan 60° = h/d, so h = 7√3 m.\n"
     "Height of the tower = 7 + 7√3 = 7(√3 + 1) ≈ 19.1 m."),
    (M, "10", "Probability", 2,
     "A die is thrown once. Find the probability of getting (a) a prime number, (b) a number lying between 2 and 6.",
     "Total number of outcomes = 6.\n"
     "(a) Prime numbers: 2, 3, 5. P = 3/6 = 1/2.\n"
     "(b) Numbers between 2 and 6: 3, 4, 5. P = 3/6 = 1/2."),
    # ======================= Class 12 — Physics =======================
    (P, "12", "Electric Charges and Fields", 3,
     "State Gauss's law in electrostatics. Use it to obtain the electric field due to an infinitely long straight wire with uniform linear charge density λ.",
     "Gauss's law: the total electric flux through a closed surface is $\\dfrac{1}{\\varepsilon_0}$ times the net charge enclosed, $\\oint \\vec E\\cdot d\\vec S = \\dfrac{q}{\\varepsilon_0}$.\n"
     "Take a cylindrical Gaussian surface of radius r and length l, coaxial with the wire. By symmetry E is radial and has the same magnitude at all points of the curved surface; the flux through the two flat ends is zero.\n"
     "Flux $= E(2\\pi r l)$ and charge enclosed $= \\lambda l$. So $E(2\\pi r l) = \\dfrac{\\lambda l}{\\varepsilon_0}$, giving $E = \\dfrac{\\lambda}{2\\pi\\varepsilon_0 r}$, directed radially outward for positive λ."),
    (P, "12", "Electrostatic Potential and Capacitance", 2,
     "Capacitors of 2 μF, 3 μF and 6 μF are connected in series across a 12 V battery. Find the equivalent capacitance and the charge on each capacitor.",
     "$\\dfrac1C = \\dfrac12 + \\dfrac13 + \\dfrac16 = 1$, so C = 1 μF.\n"
     "In series every capacitor carries the same charge: Q = CV = 1 μF × 12 V = 12 μC."),
    (P, "12", "Current Electricity", 3,
     "Define drift velocity. Derive the relation between the current in a conductor and the drift velocity of its free electrons.",
     "Drift velocity is the average velocity with which the free electrons of a conductor drift, opposite to the applied electric field.\n"
     "Consider a conductor of cross-sectional area A with n free electrons per unit volume. In time Δt the electrons move a distance $v_d\\Delta t$, so all the electrons in the volume $A v_d \\Delta t$ cross a given section.\n"
     "Charge crossing $= neAv_d\\Delta t$. Therefore $I = \\dfrac{\\Delta Q}{\\Delta t} = neAv_d$."),
    (P, "12", "Moving Charges and Magnetism", 3,
     "State the Biot–Savart law. Use it to find the magnetic field at the centre of a circular loop of radius R carrying a current I.",
     "Biot–Savart law: the field due to a current element $I\\,d\\vec l$ at a point at position $\\vec r$ from it is $d\\vec B = \\dfrac{\\mu_0}{4\\pi}\\dfrac{I\\,d\\vec l \\times \\vec r}{r^3}$.\n"
     "At the centre of the loop every element is perpendicular to the radius, so $dB = \\dfrac{\\mu_0}{4\\pi}\\dfrac{I\\,dl}{R^2}$, and all contributions are in the same direction (along the axis).\n"
     "$B = \\dfrac{\\mu_0 I}{4\\pi R^2}\\oint dl = \\dfrac{\\mu_0 I}{4\\pi R^2}(2\\pi R) = \\dfrac{\\mu_0 I}{2R}$."),
    (P, "12", "Electromagnetic Induction", 3,
     "State Faraday's law of electromagnetic induction and Lenz's law. Show that Lenz's law is a consequence of the conservation of energy.",
     "Faraday's law: the magnitude of the emf induced in a circuit equals the rate of change of magnetic flux through it, $e = -\\dfrac{d\\Phi}{dt}$.\n"
     "Lenz's law: the induced current flows in such a direction that it opposes the change in flux that produces it.\n"
     "Energy: when the north pole of a magnet is pushed towards a coil, the induced current makes the near face of the coil a north pole, which repels the magnet. Work must be done against this repulsion, and this work appears as the electrical energy (heat) in the coil. If the current flowed the other way the magnet would be attracted and gain kinetic energy without any work being done, which would violate the conservation of energy."),
    (P, "12", "Alternating Current", 3,
     "A series LCR circuit has L = 2 H, C = 32 μF and R = 10 Ω. Find (a) its resonant angular frequency and (b) its quality factor.",
     "(a) $\\omega_0 = \\dfrac{1}{\\sqrt{LC}} = \\dfrac{1}{\\sqrt{2 \\times 32\\times10^{-6}}} = \\dfrac{1}{8\\times10^{-3}} = 125$ rad/s.\n"
     "(b) $Q = \\dfrac{\\omega_0 L}{R} = \\dfrac{125 \\times 2}{10} = 25$."),
    (P, "12", "Wave Optics", 3,
     "In Young's double-slit experiment, write the conditions for constructive and destructive interference in terms of path difference, and the expression for fringe width. How does the fringe width change if the whole apparatus is immersed in water?",
     "Constructive interference (bright fringe): path difference $= n\\lambda$, n = 0, 1, 2, …\n"
     "Destructive interference (dark fringe): path difference $= (2n+1)\\dfrac{\\lambda}{2}$.\n"
     "Fringe width $\\beta = \\dfrac{\\lambda D}{d}$, where D is the distance of the screen and d the separation of the slits.\n"
     "In water the wavelength becomes $\\lambda/\\mu$, so the fringe width decreases to $\\beta/\\mu$ (about three-fourths of its value in air, since μ = 4/3)."),
    (P, "12", "Dual Nature of Radiation and Matter", 3,
     "Write Einstein's photoelectric equation. Use it to explain (a) the existence of a threshold frequency and (b) why the maximum kinetic energy of the photoelectrons does not depend on the intensity of light.",
     "Einstein's equation: $K_{max} = h\\nu - \\phi_0$, where $\\phi_0 = h\\nu_0$ is the work function of the metal.\n"
     "(a) Since kinetic energy cannot be negative, emission is possible only if $h\\nu \\ge \\phi_0$, i.e. $\\nu \\ge \\nu_0$. Below the threshold frequency $\\nu_0$ no electron is emitted, however intense the light.\n"
     "(b) Each electron absorbs one photon of energy $h\\nu$. Increasing the intensity increases the number of photons (and so the photocurrent) but not the energy of each photon, so $K_{max}$ depends only on the frequency."),
    (P, "12", "Atoms", 5,
     "State Bohr's postulates for the hydrogen atom and derive the expression for the radius of the nth orbit.",
     "Postulates: (i) The electron revolves round the nucleus in certain stable (stationary) orbits without radiating energy. (ii) Only those orbits are allowed in which the angular momentum of the electron is an integral multiple of $\\dfrac{h}{2\\pi}$: $mvr = \\dfrac{nh}{2\\pi}$. (iii) When the electron jumps from a higher to a lower orbit, a photon of energy $h\\nu = E_i - E_f$ is emitted.\n"
     "Derivation: the electrostatic force provides the centripetal force, $\\dfrac{mv^2}{r} = \\dfrac{1}{4\\pi\\varepsilon_0}\\dfrac{e^2}{r^2}$ … (1)\n"
     "From the quantum condition, $v = \\dfrac{nh}{2\\pi mr}$ … (2)\n"
     "Substituting (2) in (1): $\\dfrac{m}{r}\\cdot\\dfrac{n^2h^2}{4\\pi^2m^2r^2} = \\dfrac{e^2}{4\\pi\\varepsilon_0 r^2}$, which gives $r_n = \\dfrac{n^2h^2\\varepsilon_0}{\\pi m e^2}$.\n"
     "So $r_n \\propto n^2$; for n = 1 the radius is 0.53 Å (the Bohr radius)."),
    (P, "12", "Semiconductor Electronics", 2,
     "Distinguish between n-type and p-type semiconductors (two points).",
     "n-type: obtained by doping silicon or germanium with a pentavalent impurity (e.g. phosphorus, arsenic); electrons are the majority carriers and holes the minority carriers.\n"
     "p-type: obtained by doping with a trivalent impurity (e.g. boron, aluminium, indium); holes are the majority carriers and electrons the minority carriers.\n"
     "Both types are electrically neutral as a whole."),
    # ======================= Class 12 — Chemistry =======================
    (C, "12", "Solutions", 2,
     "State Raoult's law for a solution of volatile liquids. What is an ideal solution? Give one example.",
     "Raoult's law: for a solution of volatile liquids, the partial vapour pressure of each component is directly proportional to its mole fraction in the solution, $p_A = x_A p_A^\\circ$.\n"
     "An ideal solution obeys Raoult's law over the whole range of concentration; for it $\\Delta H_{mix} = 0$ and $\\Delta V_{mix} = 0$.\n"
     "Example: benzene and toluene (or n-hexane and n-heptane)."),
    (C, "12", "Solutions", 3,
     "1.8 g of glucose (molar mass 180 g/mol) is dissolved in 100 g of water. Calculate the boiling point of the solution. (Kb for water = 0.52 K kg/mol; boiling point of water = 373.15 K)",
     "Moles of glucose = 1.8/180 = 0.01 mol. Molality = 0.01 mol / 0.100 kg = 0.1 mol/kg.\n"
     "$\\Delta T_b = K_b \\times m = 0.52 \\times 0.1 = 0.052$ K.\n"
     "Boiling point of the solution = 373.15 + 0.052 = 373.202 K."),
    (C, "12", "Electrochemistry", 3,
     "Calculate the emf at 298 K of the cell Zn | Zn²⁺ (0.1 M) || Cu²⁺ (0.01 M) | Cu. Given E°cell = 1.10 V.",
     "Cell reaction: Zn + Cu²⁺ → Zn²⁺ + Cu, with n = 2.\n"
     "Nernst equation: $E = E^\\circ - \\dfrac{0.059}{n}\\log\\dfrac{[\\text{Zn}^{2+}]}{[\\text{Cu}^{2+}]}$.\n"
     "$E = 1.10 - \\dfrac{0.059}{2}\\log\\dfrac{0.1}{0.01} = 1.10 - 0.0295 \\times 1 = 1.07$ V (approximately)."),
    (C, "12", "Chemical Kinetics", 3,
     "The rate constant of a first-order reaction is 60 s⁻¹. How much time will it take to reduce the concentration of the reactant to 1/16th of its initial value?",
     "For a first-order reaction $t = \\dfrac{2.303}{k}\\log\\dfrac{[R]_0}{[R]}$.\n"
     "$t = \\dfrac{2.303}{60}\\log 16 = \\dfrac{2.303 \\times 1.204}{60} = 4.6\\times10^{-2}$ s.\n"
     "(Check: 1/16 = (1/2)⁴, i.e. four half-lives of 0.693/60 = 0.01155 s each.)"),
    (C, "12", "The d- and f-Block Elements", 3,
     "Give reasons: (a) transition metals and many of their compounds act as good catalysts; (b) most transition metal ions are coloured; (c) zinc is not regarded as a transition element.",
     "(a) They can show variable oxidation states and form unstable intermediate compounds; they also provide a large surface area on which the reactants are adsorbed.\n"
     "(b) They have partly filled d orbitals. An electron can be promoted from a lower to a higher d level (d–d transition) by absorbing visible light, and the ion shows the complementary colour.\n"
     "(c) Zinc has a completely filled d subshell (3d¹⁰) in its ground state as well as in its common oxidation state (Zn²⁺)."),
    (C, "12", "Coordination Compounds", 3,
     "Using valence bond theory, give the hybridisation, shape and magnetic behaviour of [Fe(CN)₆]⁴⁻ and [FeF₆]³⁻.",
     "[Fe(CN)₆]⁴⁻: Fe²⁺ is 3d⁶. CN⁻ is a strong-field ligand and pairs up the electrons, leaving two 3d orbitals vacant. Hybridisation d²sp³ (inner-orbital complex), octahedral, no unpaired electron, so diamagnetic.\n"
     "[FeF₆]³⁻: Fe³⁺ is 3d⁵. F⁻ is a weak-field ligand, so there is no pairing. Hybridisation sp³d² (outer-orbital complex), octahedral, five unpaired electrons, so strongly paramagnetic."),
    (C, "12", "Haloalkanes and Haloarenes", 3,
     "Distinguish between SN1 and SN2 reactions on the basis of (a) the number of steps and molecularity, (b) stereochemistry, (c) the order of reactivity of alkyl halides.",
     "(a) SN1 takes place in two steps through a carbocation; the rate depends only on the alkyl halide (unimolecular, first order). SN2 takes place in one step through a transition state; the rate depends on both the alkyl halide and the nucleophile (bimolecular, second order).\n"
     "(b) SN1 gives racemisation (attack on the planar carbocation from both sides). SN2 gives inversion of configuration (back-side attack).\n"
     "(c) SN1: tertiary > secondary > primary (stability of the carbocation). SN2: primary > secondary > tertiary (steric hindrance)."),
    (C, "12", "Alcohols, Phenols and Ethers", 3,
     "How will you bring about these conversions? (a) Ethanol to ethanal, (b) phenol to 2,4,6-tribromophenol, (c) propene to propan-2-ol.",
     "(a) Oxidise ethanol with pyridinium chlorochromate (PCC): CH₃CH₂OH → CH₃CHO.\n"
     "(b) Treat phenol with bromine water: a white precipitate of 2,4,6-tribromophenol is formed (C₆H₅OH + 3Br₂ → C₆H₂Br₃OH + 3HBr).\n"
     "(c) Acid-catalysed hydration of propene (H₂O/H⁺); addition follows Markovnikov's rule: CH₃–CH=CH₂ + H₂O → CH₃–CH(OH)–CH₃."),
    (C, "12", "Aldehydes, Ketones and Carboxylic Acids", 3,
     "Explain, with one equation each, (a) aldol condensation and (b) the Cannizzaro reaction.",
     "(a) Aldol condensation: aldehydes and ketones with at least one α-hydrogen react in the presence of dilute alkali to form a β-hydroxy aldehyde or ketone (aldol), which loses water on heating to give an α,β-unsaturated carbonyl compound.\n"
     "2CH₃CHO → CH₃–CH(OH)–CH₂–CHO → (heat) CH₃–CH=CH–CHO (but-2-enal) + H₂O.\n"
     "(b) Cannizzaro reaction: aldehydes with no α-hydrogen, on treatment with concentrated alkali, undergo self oxidation and reduction; one molecule is reduced to the alcohol and another is oxidised to the salt of the acid.\n"
     "2HCHO + conc. KOH → CH₃OH + HCOOK."),
    (C, "12", "Amines", 2,
     "Arrange in increasing order of basic strength in aqueous solution and give a reason: C₆H₅NH₂, NH₃, C₂H₅NH₂, (C₂H₅)₂NH.",
     "C₆H₅NH₂ < NH₃ < C₂H₅NH₂ < (C₂H₅)₂NH.\n"
     "Reason: in aniline the lone pair on nitrogen is delocalised into the benzene ring, so it is least available. Alkyl groups increase the electron density on nitrogen by their +I effect, so alkylamines are stronger bases than ammonia, and the secondary amine with two ethyl groups is the strongest."),
    # ======================= Class 12 — Biology =======================
    (B, "12", "Sexual Reproduction in Flowering Plants", 3,
     "What is double fertilisation? Name the products formed and state what each develops into.",
     "The pollen tube releases two male gametes into the embryo sac.\n"
     "(i) Syngamy: one male gamete fuses with the egg to form the diploid zygote, which develops into the embryo.\n"
     "(ii) Triple fusion: the other male gamete fuses with the two polar nuclei of the central cell to form the triploid primary endosperm nucleus (PEN), which develops into the endosperm that nourishes the embryo.\n"
     "As two fusions take place in the same embryo sac, the event is called double fertilisation; it is unique to flowering plants."),
    (B, "12", "Human Reproduction", 5,
     "Describe the events of the menstrual cycle, mentioning the role of the pituitary and ovarian hormones.",
     "The cycle lasts about 28 days.\n"
     "1. Menstrual phase (days 1–5): if fertilisation does not occur, the endometrium breaks down and is shed with blood.\n"
     "2. Follicular (proliferative) phase (days 6–13): FSH from the pituitary stimulates the primary follicles to grow into a mature Graafian follicle. The growing follicles secrete estrogen, which regenerates the endometrium.\n"
     "3. Ovulation (about day 14): LH and FSH reach a peak. The LH surge ruptures the Graafian follicle and the ovum is released.\n"
     "4. Luteal (secretory) phase (days 15–28): the ruptured follicle becomes the corpus luteum, which secretes large amounts of progesterone needed to maintain the endometrium for implantation.\n"
     "In the absence of fertilisation the corpus luteum degenerates, progesterone falls, the endometrium disintegrates and a new cycle begins."),
    (B, "12", "Reproductive Health", 2,
     "What are intra-uterine devices (IUDs)? How do copper-releasing IUDs prevent pregnancy?",
     "IUDs are devices inserted by a doctor or trained nurse into the uterus through the vagina, e.g. Lippes loop (non-medicated), CuT and Multiload 375 (copper-releasing), LNG-20 (hormone-releasing).\n"
     "They increase phagocytosis of sperms within the uterus, and the copper ions released suppress the motility and fertilising capacity of the sperms."),
    (B, "12", "Principles of Inheritance and Variation", 3,
     "State Mendel's law of independent assortment. Explain it with the result of a dihybrid cross.",
     "Law: when two pairs of traits are combined in a hybrid, the segregation of one pair of characters is independent of the other pair.\n"
     "Cross: round yellow (RRYY) × wrinkled green (rryy) pea plants give F₁ plants that are all round yellow (RrYy).\n"
     "Each F₁ plant forms four types of gametes (RY, Ry, rY, ry) in equal numbers. On selfing, the F₂ generation shows round yellow : round green : wrinkled yellow : wrinkled green = 9 : 3 : 3 : 1.\n"
     "The appearance of the new combinations (round green and wrinkled yellow) shows that the two pairs of factors assort independently."),
    (B, "12", "Principles of Inheritance and Variation", 3,
     "A woman who is a carrier of colour blindness marries a man with normal vision. With the help of a cross, find the chance of their sons and daughters being colour-blind.",
     "Colour blindness is an X-linked recessive trait. Mother: X Xᶜ (carrier); father: X Y (normal).\n"
     "Gametes: mother X and Xᶜ; father X and Y.\n"
     "Offspring: X X (normal daughter), X Xᶜ (carrier daughter), X Y (normal son), Xᶜ Y (colour-blind son).\n"
     "So 50% of the sons are likely to be colour-blind. No daughter is colour-blind, but 50% of the daughters are carriers."),
    (B, "12", "Molecular Basis of Inheritance", 3,
     "Describe the Hershey and Chase experiment. What did it prove?",
     "They grew bacteriophages in a medium containing radioactive phosphorus (³²P), which labelled the DNA, and others in a medium with radioactive sulphur (³⁵S), which labelled the protein coat.\n"
     "The phages were allowed to infect E. coli; the viral coats were then removed by agitation in a blender, and the bacteria were separated from the viral particles by centrifugation.\n"
     "Bacteria infected with ³²P-labelled phages were radioactive, while those infected with ³⁵S-labelled phages were not; the ³⁵S stayed in the supernatant.\n"
     "Conclusion: it is DNA, and not protein, that enters the bacterium and acts as the genetic material."),
    (B, "12", "Molecular Basis of Inheritance", 5,
     "Explain the lac operon of E. coli. How is it switched on in the presence of lactose?",
     "The lac operon is a group of genes with a common promoter that controls the breakdown of lactose. It consists of:\n"
     "- the regulator gene i, which codes for the repressor protein;\n"
     "- the promoter (p), where RNA polymerase binds, and the operator (o), where the repressor binds;\n"
     "- three structural genes: z (β-galactosidase, which splits lactose into galactose and glucose), y (permease, which increases the entry of lactose into the cell) and a (transacetylase).\n"
     "In the absence of lactose: the repressor binds to the operator and prevents RNA polymerase from transcribing the structural genes, so the operon is switched off.\n"
     "In the presence of lactose: lactose (the inducer) binds to the repressor and inactivates it. The repressor can no longer bind to the operator, RNA polymerase transcribes the structural genes and the three enzymes are made.\n"
     "This regulation by the repressor is called negative regulation."),
    (B, "12", "Evolution", 3,
     "State the Hardy–Weinberg principle. Name any four factors that affect Hardy–Weinberg equilibrium.",
     "The allele frequencies in a population are stable and remain constant from generation to generation, i.e. the gene pool stays constant (genetic equilibrium). The sum of all the allelic frequencies is 1.\n"
     "For two alleles with frequencies p and q: $p^2 + 2pq + q^2 = 1$, where p² and q² are the frequencies of the two homozygotes and 2pq that of the heterozygote.\n"
     "Factors that disturb the equilibrium (any four): gene migration (gene flow), genetic drift, mutation, genetic recombination and natural selection."),
    (B, "12", "Biotechnology: Principles and Processes", 3,
     "Name the three steps of each cycle of the polymerase chain reaction (PCR) and say what happens in each.",
     "1. Denaturation: the double-stranded DNA is heated so that the two strands separate.\n"
     "2. Annealing: two sets of primers (short, chemically synthesised oligonucleotides complementary to the ends of the target region) bind to the separated strands on cooling.\n"
     "3. Extension: the thermostable Taq DNA polymerase (from Thermus aquaticus) extends the primers using the nucleotides provided, copying the template.\n"
     "Repeating the cycle many times amplifies the DNA segment about a billion times."),
    (B, "12", "Biotechnology and its Applications", 3,
     "How does the Bt toxin produced in Bt cotton kill insect pests such as the bollworm? Why does the toxin not kill the bacterium that makes it?",
     "Bacillus thuringiensis forms crystals of an insecticidal protein coded by cry genes (e.g. cryIAc and cryIIAb control cotton bollworms).\n"
     "In the bacterium the protein exists as an inactive protoxin, so it does not harm the bacterium.\n"
     "When an insect eats the plant, the alkaline pH of its gut dissolves the crystals and converts the protoxin into the active toxin. The toxin binds to the surface of the midgut epithelial cells and creates pores; the cells swell and burst, and the insect dies."),
    # ======================= Class 12 — Mathematics =======================
    (M, "12", "Relations and Functions", 3,
     "Show that the relation R on the set of integers Z defined by R = {(a, b) : 5 divides a − b} is an equivalence relation.",
     "Reflexive: for every integer a, a − a = 0 is divisible by 5, so (a, a) ∈ R.\n"
     "Symmetric: if (a, b) ∈ R then a − b = 5k for some integer k, so b − a = 5(−k) is divisible by 5 and (b, a) ∈ R.\n"
     "Transitive: if (a, b) ∈ R and (b, c) ∈ R then a − b = 5k and b − c = 5m, so a − c = 5(k + m) is divisible by 5 and (a, c) ∈ R.\n"
     "Hence R is reflexive, symmetric and transitive, i.e. an equivalence relation."),
    (M, "12", "Inverse Trigonometric Functions", 2,
     "Find the value of $\\tan^{-1}(1) + \\cos^{-1}\\left(-\\dfrac12\\right) + \\sin^{-1}\\left(-\\dfrac12\\right)$.",
     "Using principal values: $\\tan^{-1}(1) = \\dfrac{\\pi}{4}$, $\\cos^{-1}\\left(-\\dfrac12\\right) = \\dfrac{2\\pi}{3}$, $\\sin^{-1}\\left(-\\dfrac12\\right) = -\\dfrac{\\pi}{6}$.\n"
     "Sum $= \\dfrac{\\pi}{4} + \\dfrac{2\\pi}{3} - \\dfrac{\\pi}{6} = \\dfrac{3\\pi + 8\\pi - 2\\pi}{12} = \\dfrac{3\\pi}{4}$."),
    (M, "12", "Determinants", 3,
     "Solve the system of equations 2x + 3y = 8 and x + 2y = 5 by the matrix method.",
     "Write AX = B with $A = \\begin{pmatrix} 2 & 3 \\\\ 1 & 2 \\end{pmatrix}$, $X = \\begin{pmatrix} x \\\\ y \\end{pmatrix}$, $B = \\begin{pmatrix} 8 \\\\ 5 \\end{pmatrix}$.\n"
     "$|A| = 4 - 3 = 1 \\ne 0$, so $A^{-1}$ exists: $A^{-1} = \\dfrac{1}{|A|}\\,\\text{adj}\\,A = \\begin{pmatrix} 2 & -3 \\\\ -1 & 2 \\end{pmatrix}$.\n"
     "$X = A^{-1}B = \\begin{pmatrix} 16 - 15 \\\\ -8 + 10 \\end{pmatrix} = \\begin{pmatrix} 1 \\\\ 2 \\end{pmatrix}$.\n"
     "Hence x = 1, y = 2."),
    (M, "12", "Application of Derivatives", 3,
     "Find the intervals in which the function $f(x) = 2x^3 - 3x^2 - 36x + 7$ is (a) strictly increasing, (b) strictly decreasing.",
     "$f'(x) = 6x^2 - 6x - 36 = 6(x - 3)(x + 2)$, which is zero at x = −2 and x = 3.\n"
     "(a) $f'(x) > 0$ for $x < -2$ and for $x > 3$: f is strictly increasing in $(-\\infty, -2)$ and $(3, \\infty)$.\n"
     "(b) $f'(x) < 0$ for $-2 < x < 3$: f is strictly decreasing in $(-2, 3)$."),
    (M, "12", "Application of Derivatives", 3,
     "Find two positive numbers whose sum is 15 and the sum of whose squares is minimum.",
     "Let the numbers be x and 15 − x. $S(x) = x^2 + (15 - x)^2$.\n"
     "$S'(x) = 2x - 2(15 - x) = 4x - 30 = 0$ gives $x = \\dfrac{15}{2}$.\n"
     "$S''(x) = 4 > 0$, so S is minimum at $x = \\dfrac{15}{2}$.\n"
     "The numbers are $\\dfrac{15}{2}$ and $\\dfrac{15}{2}$."),
    (M, "12", "Integrals", 3,
     "Evaluate $\\displaystyle\\int_0^{\\pi/2} \\dfrac{\\sin x}{\\sin x + \\cos x}\\,dx$.",
     "Let $I = \\displaystyle\\int_0^{\\pi/2} \\dfrac{\\sin x}{\\sin x + \\cos x}\\,dx$ … (1)\n"
     "Using $\\int_0^a f(x)\\,dx = \\int_0^a f(a - x)\\,dx$: $I = \\displaystyle\\int_0^{\\pi/2} \\dfrac{\\cos x}{\\cos x + \\sin x}\\,dx$ … (2)\n"
     "Adding (1) and (2): $2I = \\displaystyle\\int_0^{\\pi/2} 1\\,dx = \\dfrac{\\pi}{2}$.\n"
     "Hence $I = \\dfrac{\\pi}{4}$."),
    (M, "12", "Application of Integrals", 3,
     "Using integration, find the area of the region bounded by the ellipse $\\dfrac{x^2}{16} + \\dfrac{y^2}{9} = 1$.",
     "The ellipse is symmetrical about both axes, so the area is 4 times the area in the first quadrant, where $y = \\dfrac34\\sqrt{16 - x^2}$.\n"
     "Area $= 4\\displaystyle\\int_0^4 \\dfrac34\\sqrt{16 - x^2}\\,dx = 3\\left[\\dfrac x2\\sqrt{16 - x^2} + 8\\sin^{-1}\\dfrac x4\\right]_0^4$\n"
     "$= 3\\left[0 + 8 \\times \\dfrac{\\pi}{2}\\right] = 12\\pi$ sq. units."),
    (M, "12", "Differential Equations", 3,
     "Find the general solution of the differential equation $\\dfrac{dy}{dx} + \\dfrac yx = x^2$, x > 0.",
     "This is a linear equation $\\dfrac{dy}{dx} + Py = Q$ with $P = \\dfrac1x$ and $Q = x^2$.\n"
     "Integrating factor $= e^{\\int \\frac1x dx} = e^{\\ln x} = x$.\n"
     "Solution: $y \\cdot x = \\displaystyle\\int x^2 \\cdot x\\,dx + C = \\dfrac{x^4}{4} + C$.\n"
     "Hence $y = \\dfrac{x^3}{4} + \\dfrac Cx$."),
    (M, "12", "Vector Algebra", 3,
     "Find the area of the triangle with vertices A(1, 1, 2), B(2, 3, 5) and C(1, 5, 5).",
     "$\\vec{AB} = \\hat i + 2\\hat j + 3\\hat k$ and $\\vec{AC} = 4\\hat j + 3\\hat k$.\n"
     "$\\vec{AB} \\times \\vec{AC} = (6 - 12)\\hat i - (3 - 0)\\hat j + (4 - 0)\\hat k = -6\\hat i - 3\\hat j + 4\\hat k$.\n"
     "$|\\vec{AB} \\times \\vec{AC}| = \\sqrt{36 + 9 + 16} = \\sqrt{61}$.\n"
     "Area of the triangle $= \\dfrac12|\\vec{AB} \\times \\vec{AC}| = \\dfrac{\\sqrt{61}}{2}$ sq. units."),
    (M, "12", "Probability", 3,
     "Bag I contains 3 red and 4 black balls and Bag II contains 5 red and 6 black balls. One ball is drawn at random from one of the bags and is found to be red. Find the probability that it was drawn from Bag II.",
     "Let $E_1$, $E_2$ be the events of choosing Bag I and Bag II, and A the event of drawing a red ball.\n"
     "$P(E_1) = P(E_2) = \\dfrac12$, $P(A|E_1) = \\dfrac37$, $P(A|E_2) = \\dfrac{5}{11}$.\n"
     "By Bayes' theorem, $P(E_2|A) = \\dfrac{\\frac12 \\cdot \\frac{5}{11}}{\\frac12 \\cdot \\frac37 + \\frac12 \\cdot \\frac{5}{11}} = \\dfrac{\\frac{5}{11}}{\\frac{33 + 35}{77}} = \\dfrac{35}{68}$."),
]
