# print("STEP1 : 점수 변수 준비")
# ppe_score = 90 
# education_score = 80
# equipment_score = 80
# inspection_score = 95
# clean_score = 70

# print(f"ppe 점수: {ppe_score}")
# print(f"education 점수: {education_score}")
# print(f"equipment 점수: {equipment_score}")
# print(f"inspection 점수: {inspection_score}")
# print(f"clean 점수: {clean_score}")
# print("--------------------------------")

# print("STEP2 : 종합 점수 계산")
# total = ppe_score + education_score + equipment_score + inspection_score + clean_score
# average = total / 5
# percentage = average / 100 * 100

# print(f"합계: {total}")
# print(f"평균: {average}")
# print(f"백분율: {percentage}%")
# print("--------------------------------")

# print("STEP3 : 가중치 적용")
# weighted_total = (ppe_score * 1.5) + (education_score * 1.2) + equipment_score + inspection_score + clean_score
# weighted_average = weighted_total / 5.7

# print(f"가중치 적용 합계: {weighted_total}")
# print(f"가중치 적용 평균: {weighted_average:.2f}")
# print(f"가중치 적용 백분율: {weighted_average / 100 * 100:.2f}%")
# print("--------------------------------")

# print("STEP4 : 위반 감점")
# violation_score = 2
# penalty_score = 5
# deduction_score = violation_score * penalty_score

# print(f"위반 감점: {deduction_score}")
# print("--------------------------------")

# print("STEP1 : 임계값 설정")
# DANGER_SCORE = 70
# WARN_SCROE = 50
# SAFE_SCORE = 30

# print(f"위험 점수: {DANGER_SCORE}")
# print(f"경보 점수: {WARN_SCROE}")
# print(f"안전 점수: {SAFE_SCORE}")
# print("--------------------------------")

# print("STEP2 : 단일 점수 비교)")
# score = 65
# print(f"위험점수: {score}")
# danger = score >= DANGER_SCORE
# warn = score >= WARN_SCROE
# safe = score >= SAFE_SCORE

# print(f"위험 상태: {danger}")
# print(f"경보 상태: {warn}")
# print(f"안전 상태: {safe}")
# print("--------------------------------")

# print("STEP3: 작업자 3명 비교")
# worker_a = 80
# worker_b = 55
# worker_c = 25

# print(f"A가 B보다 위험한가? {worker_a > worker_b}")
# print(f"B가 C보다 위험한가? {worker_b > worker_c}")
# print(f"C가 A보다 위험한가? {worker_c > worker_a}")
# print("--------------------------------")

# print("STEP4: 연쇄 비교")
# vaild = 0 <= score <= 100

# print(f"유효한 점수인가? {vaild}")

# print("STEP1: 작업자 상태 입력")
# worker_name = "안준범"
# print(worker_name)
# helmet = True
# vest = True
# shoes = True

# score = 85
# start_hour = 9
# end_hour = 18
# now_hour = 10
# print("---------------")

# print("STEP2: 단계별 조건 평가")
# all_ppe = helmet and vest and shoes
# print(f"보호구 모두 착용: all_ppe")

# any_off = not helmet or not vest or not shoes
# print(f"보호구 미착용 여부: {any_off}")

# score_ok = score >= 70
# time_ok = 9 <= now_hour <= 18

# can_work = all_ppe and score_ok and time_ok

# print(f"안전 점수 충족: {score_ok}")
# print(f"작업 시간 충족: {time_ok}")
# print(f"작업 가능 여부: {can_work}")

# camera_id = "CAM03"
# print(camera_id[0])
# print(camera_id[1])
# print(camera_id[2])
# print(camera_id[3])

# worker_name = input("이름을 입력하세요: ")
# worker = len(worker_name)
# print(worker)
# print(type(len(worker_name)))
# print(worker_name[len(worker_name) - 1])

# worker_id = "W2026045"
# print(worker_id[1:5])

# print("STEP1 : 표준 형식 분리")
# timestamp = "2026-04-30 09:15:23"
# year = timestamp[0:4]
# month = timestamp[5:7]
# day = timestamp[8:10]
# hour = timestamp[11:13]
# minute = timestamp[14:16]
# second = timestamp[17:]

# print(f"{year}년/{month}월/{day}일/{hour}시/{minute}분/{second}초")
# print("----------")

# print("STEP2 : 음수 인덱스")
# a = "2026-04-30 09:15:23 안전모 미착용"

# print(f"시각 : {a[0:10]}")
# print(f"메시지 : {a[20:]}")
# print(f"끝 : {a[-4:]}")
# print("----------")

# print("STEP3 : 스텝 활용")
# print(f"역순 : {timestamp[::-1]}")
# print(f"2글자씩 : {timestamp[::2]}")

text = "               안준범          "
print(f"[{text.strip()}]")
print(f"[{text.lstrip()}]")
print(f"[{text.rstrip()}]")

alert = "*****위험감지*****"
print(alert.lstrip("*"))

raw = "     cam01     "
print(raw.strip().upper())