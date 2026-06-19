import csv
import random
import math
from collections import OrderedDict

random.seed(42)

regions = OrderedDict([
    (1, 'North'), (2, 'South'), (3, 'East'),
    (4, 'West'), (5, 'Central'), (6, 'Northeast')
])

states_data = OrderedDict([
    (1,  ('Uttar Pradesh',    5, 200_000_000, ['Lucknow', 'Kanpur', 'Varanasi', 'Agra', 'Prayagraj'])),
    (2,  ('Maharashtra',      4, 120_000_000, ['Mumbai', 'Pune', 'Nagpur', 'Thane'])),
    (3,  ('Bihar',            3, 120_000_000, ['Patna', 'Gaya', 'Muzaffarpur', 'Bhagalpur'])),
    (4,  ('West Bengal',      3, 100_000_000, ['Kolkata', 'Howrah', 'Darjeeling', 'Bardhaman'])),
    (5,  ('Madhya Pradesh',   5,  80_000_000, ['Bhopal', 'Indore', 'Gwalior', 'Jabalpur'])),
    (6,  ('Tamil Nadu',       2,  75_000_000, ['Chennai', 'Coimbatore', 'Madurai'])),
    (7,  ('Rajasthan',        4,  75_000_000, ['Jaipur', 'Jodhpur', 'Udaipur', 'Kota'])),
    (8,  ('Karnataka',        2,  65_000_000, ['Bengaluru', 'Mysuru', 'Hubli'])),
    (9,  ('Gujarat',          4,  65_000_000, ['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot'])),
    (10, ('Andhra Pradesh',   2,  55_000_000, ['Visakhapatnam', 'Vijayawada', 'Guntur'])),
    (11, ('Odisha',           3,  45_000_000, ['Bhubaneswar', 'Cuttack', 'Rourkela'])),
    (12, ('Telangana',        2,  40_000_000, ['Hyderabad', 'Warangal', 'Nizamabad'])),
    (13, ('Kerala',           2,  35_000_000, ['Thiruvananthapuram', 'Kochi', 'Kozhikode'])),
    (14, ('Jharkhand',        3,  35_000_000, ['Ranchi', 'Jamshedpur', 'Dhanbad'])),
    (15, ('Assam',            6,  35_000_000, ['Guwahati', 'Silchar', 'Dibrugarh'])),
    (16, ('Punjab',           1,  30_000_000, ['Chandigarh', 'Ludhiana', 'Amritsar'])),
    (17, ('Haryana',          1,  30_000_000, ['Faridabad', 'Gurugram', 'Panipat'])),
    (18, ('Chhattisgarh',     5,  30_000_000, ['Raipur', 'Bilaspur', 'Durg'])),
    (19, ('Delhi',            1,  20_000_000, ['New Delhi', 'Central Delhi', 'South Delhi'])),
    (20, ('Jammu & Kashmir',  1,  15_000_000, ['Srinagar', 'Jammu', 'Anantnag'])),
    (21, ('Uttarakhand',      1,  12_000_000, ['Dehradun', 'Haridwar', 'Nainital'])),
    (22, ('Himachal Pradesh', 1,   7_000_000, ['Shimla', 'Dharamshala', 'Mandi'])),
    (23, ('Tripura',          6,   4_000_000, ['Agartala', 'Udaipur', 'Dharmanagar'])),
    (24, ('Meghalaya',        6,   3_500_000, ['Shillong', 'Tura', 'Jowai'])),
    (25, ('Manipur',          6,   3_000_000, ['Imphal', 'Bishnupur', 'Thoubal'])),
    (26, ('Nagaland',         6,   2_500_000, ['Kohima', 'Dimapur', 'Mokokchung'])),
    (27, ('Goa',              2,   1_500_000, ['Panaji', 'Margao', 'Vasco'])),
    (28, ('Arunachal Pradesh',6,   1_500_000, ['Itanagar', 'Naharlagun', 'Pasighat'])),
    (29, ('Mizoram',          6,   1_200_000, ['Aizawl', 'Lunglei', 'Champhai'])),
    (30, ('Sikkim',           6,     700_000, ['Gangtok', 'Namchi', 'Mangan'])),
])

state_id_map = {name: sid for sid, (name, _, _, _) in states_data.items()}

# Write regions.csv
with open('regions.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['region_id', 'region_name'])
    for rid, rname in regions.items():
        w.writerow([rid, rname])

# Write states.csv
with open('states.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['state_id', 'state_name', 'region_id', 'population'])
    for sid, (sname, rid, pop, _) in states_data.items():
        w.writerow([sid, sname, rid, pop])

# Write districts.csv
districts = []
district_id = 1
with open('districts.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['district_id', 'district_name', 'state_id', 'population'])
    for sid, (sname, rid, state_pop, dist_list) in states_data.items():
        dist_pop = state_pop // len(dist_list)
        for dname in dist_list:
            w.writerow([district_id, dname, sid, dist_pop])
            districts.append((district_id, dname, sid, dist_pop))
            district_id += 1

base_birth_rate = 20.0
decline_per_year = 0.3
gender_ratio_male = 0.515
urban_birth_rate_factor = 0.75
rural_birth_rate_factor = 1.1

monthly_factors = {
    1: 0.95, 2: 0.90, 3: 0.98, 4: 0.97,
    5: 0.96, 6: 0.95, 7: 1.02, 8: 1.06,
    9: 1.10, 10: 1.05, 11: 0.98, 12: 0.97
}

years = list(range(2010, 2021))
genders = ['M', 'F']
locations = ['Urban', 'Rural']
rows = 0

with open('births.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['birth_id', 'state_id', 'district_id', 'year', 'month', 'gender', 'urban_rural', 'birth_count'])
    birth_id = 1
    for sid, (sname, rid, state_pop, dist_list) in states_data.items():
        for did, dname, dsid, dist_pop in districts:
            if dsid != sid:
                continue

            annual_base = dist_pop * base_birth_rate / 1000
            urban_pop = int(dist_pop * random.uniform(0.25, 0.45))
            rural_pop = dist_pop - urban_pop

            for year in years:
                yr_factor = 1.0 - (decline_per_year * (year - 2010) / 1000)
                for month in range(1, 13):
                    mf = monthly_factors[month]
                    noise = random.gauss(1.0, 0.08)
                    noise = max(0.7, min(1.3, noise))

                    urban_births_raw = urban_pop * base_birth_rate / 1000 / 12
                    urban_births_raw *= urban_birth_rate_factor * yr_factor * mf * noise
                    rural_births_raw = rural_pop * base_birth_rate / 1000 / 12
                    rural_births_raw *= rural_birth_rate_factor * yr_factor * mf * noise

                    urban_total = max(1, int(round(urban_births_raw)))
                    rural_total = max(1, int(round(rural_births_raw)))

                    for loc, total in [('Urban', urban_total), ('Rural', rural_total)]:
                        male_births = max(1, int(round(total * gender_ratio_male * random.uniform(0.97, 1.03))))
                        female_births = max(1, total - male_births)

                        w.writerow([birth_id, sid, did, year, month, 'M', loc, male_births])
                        birth_id += 1
                        w.writerow([birth_id, sid, did, year, month, 'F', loc, female_births])
                        birth_id += 1
                        rows += 2

print(f"Generated {rows} records in births.csv")

record_count = birth_id - 1
with open('population_stats.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['metric', 'value'])
    w.writerow(['total_birth_records', record_count])
    w.writerow(['total_states', len(states_data)])
    w.writerow(['total_districts', len(districts)])

print(f"Total birth records: {record_count}")
print("All CSV files generated successfully.")
