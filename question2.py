class PersonalInfo:
    def __init__(self, name, dob, contact, email):
        self.name = name
        self.dob = dob
        self.contact = contact
        self.email = email

    def show_personal(self):
        print(f"Name: {self.name}\nDOB: {self.dob}\nContact: {self.contact}\nEmail: {self.email}")

class Education(PersonalInfo):
    def __init__(self, name, dob, contact, email, degree, uni, year, cgpa):
        super().__init__(name, dob, contact, email)
        self.degree = degree
        self.uni = uni
        self.year = year
        self.cgpa = cgpa

    def show_education(self):
        print(f"Degree: {self.degree}\nUniversity: {self.uni}\nGrad Year: {self.year}\nCGPA: {self.cgpa}")

class Experience(Education):
    def __init__(self, name, dob, contact, email, degree, uni, year, cgpa, company, role, exp_years, skills):
        super().__init__(name, dob, contact, email, degree, uni, year, cgpa)
        self.company = company
        self.role = role
        self.exp_years = exp_years
        self.skills = skills

    def show_experience(self):
        print(f"Company: {self.company}\nRole: {self.role}\nExperience: {self.exp_years} years\nSkills: {self.skills}")

class CandidateProfile(Experience):
    def check_eligibility(self):
        if self.exp_years > 5:
            return "Eligible for Senior Role"
        return "Eligible for Junior Role"

    def display_full_profile(self):
        print("\n" + "="*20 + " CANDIDATE PROFILE " + "="*20)
        self.show_personal()
        self.show_education()
        self.show_experience()
        print(f"Status: {self.check_eligibility()}")

# Store two candidates
c1 = CandidateProfile("kuldeep", "12-05-2006", "9876543210", "kuldeep@email.com", "B.Tech", "ANITS", 2020, 8.5, "TCS", "Developer", 4, "Python, SQL")
c2 = CandidateProfile("gupta", "20-11-2007", "8765432109", "gupta@email.com", "M.Tech", "ANITS", 2012, 9.0, "Google", "Lead", 10, "Cloud, AI")

c1.display_full_profile()
c2.display_full_profile()
