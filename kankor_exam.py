import time
from datetime import datetime


def run_kankor_exam():
    print("=" * 60 + "\n  KANKOR MATH & PHYSICS SIMULATOR (30 QUESTIONS)\n" + "=" * 60)
    student_name = input("Enter your full name: ").strip() or "Candidate"
    print(f"\nWelcome, {student_name}! Instructions: Enter A, B, C, or D.\n")

    questions = [
        {"sub": "Math - Polynomials", "q": "1. Remainder when P(x) = x^3 - 4x^2 + 5x - 2 is divided by (x - 2)?", "opt": ["A) 0", "B) 2", "C) -2", "D) 4"], "ans": "A", "exp": "P(2) = 8 - 16 + 10 - 2 = 0."},
        {"sub": "Math - Polynomials", "q": "2. Degree of P(x) = (x^2 + 1)^3 * (x^4 - 5)?", "opt": ["A) 7", "B) 9", "C) 10", "D) 12"], "ans": "C", "exp": "x^6 * x^4 = x^10."},
        {"sub": "Math - Functions", "q": "3. Inverse of f(x) = (2x - 3) / 5?", "opt": ["A) (5x + 3)/2", "B) (5x - 3)/2", "C) (2x + 3)/5", "D) 5/(2x - 3)"], "ans": "A", "exp": "y = (2x - 3)/5 -> x = (5y + 3)/2."},
        {"sub": "Math - Functions", "q": "4. Domain of f(x) = sqrt(x - 4)?", "opt": ["A) x > 4", "B) x >= 4", "C) x <= 4", "D) Real numbers"], "ans": "B", "exp": "x - 4 >= 0 -> x >= 4."},
        {"sub": "Math - Trigonometry", "q": "5. Simplify: sin^2(x) + cos^2(x) + tan^2(x)", "opt": ["A) 1", "B) csc^2(x)", "C) sec^2(x)", "D) 2sin^2(x)"], "ans": "C", "exp": "1 + tan^2(x) = sec^2(x)."},
        {"sub": "Math - Trigonometry", "q": "6. If sin(x) = 3/5 (1st quadrant), find sin(2x):", "opt": ["A) 6/5", "B) 12/25", "C) 24/25", "D) 7/25"], "ans": "C", "exp": "2*(3/5)*(4/5) = 24/25."},
        {"sub": "Math - Trigonometry", "q": "7. Exact value of cos(60°) + sin(30°)?", "opt": ["A) 0", "B) 0.5", "C) 1", "D) sqrt(3)"], "ans": "C", "exp": "0.5 + 0.5 = 1."},
        {"sub": "Math - Logarithms", "q": "8. Solve: log_2(x) + log_2(x - 2) = 3", "opt": ["A) 2", "B) 4", "C) -2", "D) 8"], "ans": "B", "exp": "x(x - 2) = 8 -> x = 4."},
        {"sub": "Math - Logarithms", "q": "9. Evaluate: log_3(81) - log_5(25)", "opt": ["A) 1", "B) 2", "C) 3", "D) 4"], "ans": "B", "exp": "4 - 2 = 2."},
        {"sub": "Math - Sequences", "q": "10. 10th term of arithmetic sequence: 3, 7, 11, 15, ...?", "opt": ["A) 35", "B) 39", "C) 43", "D) 40"], "ans": "B", "exp": "3 + 9(4) = 39."},
        {"sub": "Math - Sequences", "q": "11. Sum of infinite geometric series: 4 + 2 + 1 + 1/2 + ...?", "opt": ["A) 6", "B) 7", "C) 8", "D) Infinity"], "ans": "C", "exp": "S = 4 / (1 - 0.5) = 8."},
        {"sub": "Math - Limits", "q": "12. Evaluate: lim (x -> 3) [(x^2 - 9) / (x - 3)]", "opt": ["A) 0", "B) 3", "C) 6", "D) Undefined"], "ans": "C", "exp": "x + 3 at x = 3 is 6."},
        {"sub": "Math - Limits", "q": "13. Evaluate: lim (x -> 0) [sin(5x) / x]", "opt": ["A) 0", "B) 1", "C) 5", "D) 1/5"], "ans": "C", "exp": "Standard limit sin(kx)/x = k = 5."},
        {"sub": "Math - Limits", "q": "14. Evaluate: lim (x -> inf) [(4x^2 + 3x) / (2x^2 - 5)]", "opt": ["A) 0", "B) 2", "C) 4", "D) Infinity"], "ans": "B", "exp": "Ratio of leading coefficients: 4 / 2 = 2."},
        {"sub": "Math - Derivatives", "q": "15. Derivative of f(x) = 3x^4 - 5x^2 + 7x - 9?", "opt": ["A) 12x^3 - 10x + 7", "B) 12x^3 - 5x + 7", "C) 7x^3 - 10x + 7", "D) 12x^4 - 10x^2"], "ans": "A", "exp": "Power rule gives 12x^3 - 10x + 7."},
        {"sub": "Math - Derivatives", "q": "16. Derivative of f(x) = e^(3x) + ln(x)?", "opt": ["A) e^(3x) + 1/x", "B) 3e^(3x) + 1/x", "C) 3e^(3x) + x", "D) e^(3x)/3 + 1/x"], "ans": "B", "exp": "Chain rule gives 3e^(3x) + 1/x."},
        {"sub": "Math - Derivatives", "q": "17. Slope of tangent line to y = x^2 + 2x at x = 1?", "opt": ["A) 2", "B) 3", "C) 4", "D) 5"], "ans": "C", "exp": "y' = 2x + 2 -> 2(1) + 2 = 4."},
        {"sub": "Math - Integrals", "q": "18. Indefinite integral: ∫ (6x^2 + 4x) dx", "opt": ["A) 12x + 4 + C", "B) 2x^3 + 2x^2 + C", "C) 3x^3 + 2x^2 + C", "D) 6x^3 + 4x^2 + C"], "ans": "B", "exp": "6(x^3/3) + 4(x^2/2) + C = 2x^3 + 2x^2 + C."},
        {"sub": "Math - Integrals", "q": "19. Definite integral: ∫ from 0 to 2 of (3x^2) dx", "opt": ["A) 4", "B) 6", "C) 8", "D) 12"], "ans": "C", "exp": "x^3 from 0 to 2 = 8 - 0 = 8."},
        {"sub": "Math - Integrals", "q": "20. What is ∫ cos(x) dx?", "opt": ["A) -sin(x) + C", "B) sin(x) + C", "C) tan(x) + C", "D) -cos(x) + C"], "ans": "B", "exp": "Integral of cos(x) is sin(x) + C."},
        {"sub": "Physics - Kinematics", "q": "21. Car accelerates from rest to 20 m/s in 4s. Acceleration?", "opt": ["A) 4 m/s^2", "B) 5 m/s^2", "C) 10 m/s^2", "D) 80 m/s^2"], "ans": "B", "exp": "a = (20 - 0) / 4 = 5 m/s^2."},
        {"sub": "Physics - Dynamics", "q": "22. Net force for 10 kg mass accelerating at 3 m/s^2?", "opt": ["A) 3.3 N", "B) 13 N", "C) 30 N", "D) 300 N"], "ans": "C", "exp": "F = m * a = 10 * 3 = 30 N."},
        {"sub": "Physics - Optics", "q": "23. Object at center of curvature (C) of concave mirror. Image location?", "opt": ["A) Focal point", "B) Infinity", "C) At C", "D) Behind mirror"], "ans": "C", "exp": "Real, inverted image forms at C."},
        {"sub": "Physics - Optics", "q": "24. Speed of light in medium with n = 1.5? (c = 3x10^8 m/s)", "opt": ["A) 1.5x10^8 m/s", "B) 2.0x10^8 m/s", "C) 3.0x10^8 m/s", "D) 4.5x10^8 m/s"], "ans": "B", "exp": "v = c / n = 3x10^8 / 1.5 = 2.0x10^8 m/s."},
        {"sub": "Physics - Electricity", "q": "25. 12 V battery connected to 4-ohm resistor. Current?", "opt": ["A) 0.33 A", "B) 3 A", "C) 8 A", "D) 48 A"], "ans": "B", "exp": "I = V / R = 12 / 4 = 3 A."},
        {"sub": "Physics - Magnetism", "q": "26. Two 6-ohm resistors in parallel. Equivalent resistance?", "opt": ["A) 3 ohms", "B) 6 ohms", "C) 12 ohms", "D) 36 ohms"], "ans": "A", "exp": "1/R = 1/6 + 1/6 = 1/3 -> R = 3 ohms."},
        {"sub": "Physics - Magnetism", "q": "27. Law stating induced EMF opposes change in magnetic flux?", "opt": ["A) Coulomb's Law", "B) Lenz's Law", "C) Ohm's Law", "D) Ampere's Law"], "ans": "B", "exp": "Lenz's Law opposes magnetic flux change."},
        {"sub": "Physics - Matter", "q": "28. Pressure of 200 N force on 0.5 m^2 area?", "opt": ["A) 100 Pa", "B) 200 Pa", "C) 400 Pa", "D) 1000 Pa"], "ans": "C", "exp": "P = F / A = 200 / 0.5 = 400 Pa."},
        {"sub": "Physics - Matter", "q": "29. At constant T, if ideal gas volume is halved, pressure:", "opt": ["A) Halves", "B) Unchanged", "C) Doubles", "D) Quadruples"], "ans": "C", "exp": "Boyle's Law: P1*V1 = P2*V2 -> doubles."},
        {"sub": "Physics - Nuclear", "q": "30. In alpha decay, atomic number (Z) decreases by:", "opt": ["A) 1", "B) 2", "C) 4", "D) 0"], "ans": "B", "exp": "Alpha particle has 2 protons, so Z decreases by 2."}
    ]

    math_score = 0
    physics_score = 0
    start = time.time()

    for item in questions:
        print(f"------------------------------------------------------------\n[{item['sub']}]\n{item['q']}")
        for o in item["opt"]:
            print(f"  {o}")
        while True:
            ans = input("Your Answer (A/B/C/D): ").strip().upper()
            if ans in ["A", "B", "C", "D"]:
                break
            print("Invalid! Enter A, B, C, or D.")
        if ans == item["ans"]:
            print("Correct!")
            if item["sub"].startswith("Math"):
                math_score += 1
            else:
                physics_score += 1
        else:
            print(f"Wrong! Correct answer: {item['ans']}")
        print(f"Explanation: {item['exp']}\n")

    total_score = math_score + physics_score
    total_pct = (total_score / len(questions)) * 100
    math_pct = (math_score / 20) * 100
    phys_pct = (physics_score / 10) * 100
    elapsed = int(time.time() - start).
    status = "Eligible for Computer Science Faculty" if total_pct >= 80 else "Needs More Practice"

    report = (
        f"{'=' * 60}\n"
        f"OFFICIAL KANKOR SIMULATION REPORT\n"
        f"Candidate: {student_name} | Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        f"{'-' * 60}\n"
        f"Mathematics Score : {math_score}/20 ({math_pct:.1f}%)\n"
        f"Physics Score     : {physics_score}/10 ({phys_pct:.1f}%)\n"
        f"Total Score       : {total_score}/30 ({total_pct:.2f}%)\n"
        f"Time Taken        : {elapsed} seconds\n"
        f"Status            : {status}\n"
        f"{'=' * 60}\n"
    )
    print(report)

    with open("kankor_report.txt", "a", encoding="utf-8") as file:
        file.write(report + "\n")
    print("Report saved to 'kankor_report.txt'.")


if __name__ == "__main__":
    run_kankor_exam()
