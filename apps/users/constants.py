APP_NAME = 'HSTU Attendance Portal'
FACULTY_NAME = 'Hajee Mohammad Danesh Science and Technology University'
DEPARTMENT_NAME = 'CSE'
DOWNLOAD_URL = 'https://github.com/Class-Attendance-Platform/attendance_portal_frontend/releases/latest'

FACULTY = 'COMPUTER_SCIENCE_AND_ENGINEERING'
DEPARTMENT = 'COMPUTER_SCIENCE_AND_ENGINEERING'

HSTU_DEPARTMENTS = [
    # Faculty of Computer Science and Engineering
    {'code': 'COMPUTER_SCIENCE_AND_ENGINEERING', 'name': 'Computer Science and Engineering', 'short': 'CSE', 'faculty_code': 'COMPUTER_SCIENCE_AND_ENGINEERING', 'faculty': 'Faculty of Computer Science and Engineering'},
    {'code': 'ELECTRICAL_AND_ELECTRONIC_ENGINEERING', 'name': 'Electrical and Electronic Engineering', 'short': 'EEE', 'faculty_code': 'COMPUTER_SCIENCE_AND_ENGINEERING', 'faculty': 'Faculty of Computer Science and Engineering'},
    {'code': 'INFORMATION_AND_COMMUNICATION_TECHNOLOGY', 'name': 'Information and Communication Technology', 'short': 'ICT', 'faculty_code': 'COMPUTER_SCIENCE_AND_ENGINEERING', 'faculty': 'Faculty of Computer Science and Engineering'},
    # Faculty of Engineering
    {'code': 'AGRICULTURAL_AND_INDUSTRIAL_ENGINEERING', 'name': 'Agricultural and Industrial Engineering', 'short': 'AIE', 'faculty_code': 'ENGINEERING', 'faculty': 'Faculty of Engineering'},
    {'code': 'FOOD_PROCESSING_AND_PRESERVATION', 'name': 'Food Processing and Preservation', 'short': 'FPP', 'faculty_code': 'ENGINEERING', 'faculty': 'Faculty of Engineering'},
    {'code': 'FOOD_ENGINEERING_AND_TECHNOLOGY', 'name': 'Food Engineering and Technology', 'short': 'FET', 'faculty_code': 'ENGINEERING', 'faculty': 'Faculty of Engineering'},
    {'code': 'FOOD_SCIENCE_AND_NUTRITION', 'name': 'Food Science and Nutrition', 'short': 'FSN', 'faculty_code': 'ENGINEERING', 'faculty': 'Faculty of Engineering'},
    {'code': 'ARCHITECTURE', 'name': 'Architecture', 'short': 'ARC', 'faculty_code': 'ENGINEERING', 'faculty': 'Faculty of Engineering'},
    {'code': 'CIVIL_ENGINEERING', 'name': 'Civil Engineering', 'short': 'CIE', 'faculty_code': 'ENGINEERING', 'faculty': 'Faculty of Engineering'},
    {'code': 'MECHANICAL_ENGINEERING', 'name': 'Mechanical Engineering', 'short': 'MEE', 'faculty_code': 'ENGINEERING', 'faculty': 'Faculty of Engineering'},
    # Faculty of Agriculture
    {'code': 'AGRONOMY', 'name': 'Agronomy', 'short': 'AGN', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'HORTICULTURE', 'name': 'Horticulture', 'short': 'HRT', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'SOIL_SCIENCE', 'name': 'Soil Science', 'short': 'SSC', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'ENTOMOLOGY', 'name': 'Entomology', 'short': 'ENT', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'PLANT_PATHOLOGY', 'name': 'Plant Pathology', 'short': 'PLP', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'GENETICS_AND_PLANT_BREEDING', 'name': 'Genetics and Plant Breeding', 'short': 'GPB', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'CROP_PHYSIOLOGY_AND_ECOLOGY', 'name': 'Crop Physiology and Ecology', 'short': 'CPE', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'AGRICULTURAL_EXTENSION', 'name': 'Agricultural Extension', 'short': 'AEX', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'AGRICULTURAL_CHEMISTRY', 'name': 'Agricultural Chemistry', 'short': 'ACH', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'AGROFORESTRY_AND_ENVIRONMENT', 'name': 'Agroforestry and Environment', 'short': 'AGF', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    {'code': 'BIOCHEMISTRY_AND_MOLECULAR_BIOLOGY', 'name': 'Biochemistry and Molecular Biology', 'short': 'BMB', 'faculty_code': 'AGRICULTURE', 'faculty': 'Faculty of Agriculture'},
    # Faculty of Business Studies
    {'code': 'ACCOUNTING', 'name': 'Accounting and Information Systems', 'short': 'AIS', 'faculty_code': 'BUSINESS_STUDIES', 'faculty': 'Faculty of Business Studies'},
    {'code': 'MANAGEMENT', 'name': 'Management', 'short': 'MGT', 'faculty_code': 'BUSINESS_STUDIES', 'faculty': 'Faculty of Business Studies'},
    {'code': 'FINANCE_AND_BANKING', 'name': 'Finance and Banking', 'short': 'FIN', 'faculty_code': 'BUSINESS_STUDIES', 'faculty': 'Faculty of Business Studies'},
    {'code': 'MARKETING', 'name': 'Marketing', 'short': 'MKT', 'faculty_code': 'BUSINESS_STUDIES', 'faculty': 'Faculty of Business Studies'},
    # Faculty of Science
    {'code': 'PHYSICS', 'name': 'Physics', 'short': 'PHY', 'faculty_code': 'SCIENCE', 'faculty': 'Faculty of Science'},
    {'code': 'CHEMISTRY', 'name': 'Chemistry', 'short': 'CHE', 'faculty_code': 'SCIENCE', 'faculty': 'Faculty of Science'},
    {'code': 'MATHEMATICS', 'name': 'Mathematics', 'short': 'MAT', 'faculty_code': 'SCIENCE', 'faculty': 'Faculty of Science'},
    {'code': 'STATISTICS', 'name': 'Statistics', 'short': 'STAT', 'faculty_code': 'SCIENCE', 'faculty': 'Faculty of Science'},
    # Faculty of Fisheries
    {'code': 'FISHERIES_BIOLOGY_AND_GENETICS', 'name': 'Fisheries Biology and Genetics', 'short': 'FBG', 'faculty_code': 'FISHERIES', 'faculty': 'Faculty of Fisheries'},
    {'code': 'AQUACULTURE', 'name': 'Aquaculture', 'short': 'AQC', 'faculty_code': 'FISHERIES', 'faculty': 'Faculty of Fisheries'},
    {'code': 'FISHERIES_MANAGEMENT', 'name': 'Fisheries Management', 'short': 'FM', 'faculty_code': 'FISHERIES', 'faculty': 'Faculty of Fisheries'},
    {'code': 'FISHERIES_TECHNOLOGY', 'name': 'Fisheries Technology', 'short': 'FT', 'faculty_code': 'FISHERIES', 'faculty': 'Faculty of Fisheries'},
    # Faculty of Veterinary and Animal Science
    {'code': 'ANATOMY_HISTOLOGY_AND_PHYSIOLOGY', 'name': 'Anatomy, Histology and Physiology', 'short': 'AHP', 'faculty_code': 'VETERINARY_AND_ANIMAL_SCIENCE', 'faculty': 'Faculty of Veterinary and Animal Science'},
    {'code': 'PATHOLOGY_AND_PARASITOLOGY', 'name': 'Pathology and Parasitology', 'short': 'PPS', 'faculty_code': 'VETERINARY_AND_ANIMAL_SCIENCE', 'faculty': 'Faculty of Veterinary and Animal Science'},
    {'code': 'MICROBIOLOGY_AND_PUBLIC_HEALTH', 'name': 'Microbiology and Public Health', 'short': 'MPH', 'faculty_code': 'VETERINARY_AND_ANIMAL_SCIENCE', 'faculty': 'Faculty of Veterinary and Animal Science'},
    {'code': 'PHARMACOLOGY_AND_TOXICOLOGY', 'name': 'Pharmacology and Toxicology', 'short': 'PTX', 'faculty_code': 'VETERINARY_AND_ANIMAL_SCIENCE', 'faculty': 'Faculty of Veterinary and Animal Science'},
    {'code': 'MEDICINE_SURGERY_AND_OBSTETRICS', 'name': 'Medicine, Surgery and Obstetrics', 'short': 'MSO', 'faculty_code': 'VETERINARY_AND_ANIMAL_SCIENCE', 'faculty': 'Faculty of Veterinary and Animal Science'},
    {'code': 'ANIMAL_SCIENCE_AND_NUTRITION', 'name': 'Animal Science and Nutrition', 'short': 'ASN', 'faculty_code': 'VETERINARY_AND_ANIMAL_SCIENCE', 'faculty': 'Faculty of Veterinary and Animal Science'},
    {'code': 'DAIRY_AND_POULTRY_SCIENCE', 'name': 'Dairy and Poultry Science', 'short': 'DPS', 'faculty_code': 'VETERINARY_AND_ANIMAL_SCIENCE', 'faculty': 'Faculty of Veterinary and Animal Science'},
    # Faculty of Social Science and Humanities
    {'code': 'ECONOMICS', 'name': 'Economics', 'short': 'ECN', 'faculty_code': 'SOCIAL_SCIENCE_AND_HUMANITIES', 'faculty': 'Faculty of Social Science and Humanities'},
    {'code': 'SOCIOLOGY', 'name': 'Sociology', 'short': 'SOC', 'faculty_code': 'SOCIAL_SCIENCE_AND_HUMANITIES', 'faculty': 'Faculty of Social Science and Humanities'},
    {'code': 'ENGLISH', 'name': 'English', 'short': 'ENG', 'faculty_code': 'SOCIAL_SCIENCE_AND_HUMANITIES', 'faculty': 'Faculty of Social Science and Humanities'},
    {'code': 'DEVELOPMENT_STUDIES', 'name': 'Development Studies', 'short': 'DS', 'faculty_code': 'SOCIAL_SCIENCE_AND_HUMANITIES', 'faculty': 'Faculty of Social Science and Humanities'},
    {'code': 'LAW', 'name': 'Law', 'short': 'LAW', 'faculty_code': 'SOCIAL_SCIENCE_AND_HUMANITIES', 'faculty': 'Faculty of Social Science and Humanities'},
]

FACULTIES = list(dict.fromkeys(d['faculty_code'] for d in HSTU_DEPARTMENTS))
DEPARTMENTS = [d['code'] for d in HSTU_DEPARTMENTS]
DEPARTMENT_BY_CODE = {d['code']: d for d in HSTU_DEPARTMENTS}


def faculty_for_department(code: str) -> str:
    entry = DEPARTMENT_BY_CODE.get(code)
    return entry['faculty_code'] if entry else FACULTY


LEVELS = ['First', 'Second', 'Third', 'Fourth']
TERMS = ['I', 'II']

EMAIL_MAX_LENGTH = 150
