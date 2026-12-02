# # 실습. 작업 시간 검증기
# hour = int(input("시각 (0-23): "))

# # (1) 시간대 분류 : 조건을 이름 있는 변수에 담기
# in_main = 9 <= hour < 18
# in_overtime = 18 <= hour < 22

# if in_main:
#     print("정규 작업")
# elif in_overtime:
#     print("연장 근무")
# else:
#     print("야간/심야")

# # (2) 점수와 함께 검증 : 야간에는 기준을 더 엄격하게
# score = int(input("위험 점수: "))
# if not in_main and score >= 50:
#     print("근무 시간 외 + 주의 이상 → 작업 보류")
# else:
#     print("작업 가능")

#  논리 연산자로 조건 묶기

# has_helmet = True
# has_vest = False

# print(has_helmet and has_vest)
# print(has_helmet or has_vest)
# print(not has_vest)

# if has_helmet and has_vest:
#     print("진입 허용")
# else:
#     print("개인 보호구 착용")

# score = 80
# has_helmet = False

# if score >= 70:
#     if has_helmet:
#         print("헬멧 착용")
#     else:
#         print("헬멧 미착용")
# else:
#     print("정상")

# #  평탄화
# if score >= 70 and not has_helmet:
#     print("헬멧 미착용")

#  실습. 헬멧 조끼 마스크 모두 착용 검사
# y를 입력하면 True, 그 외는 False
# h = input("헬멧? (y/n): ").lower() == "y"
# v = input("조끼? (y/n): ").lower() == "y"
# m = input("마스크? (y/n): ").lower() == "y"

# # (1) 모두 착용
# if h and v and m:
#     print("✓ 모든 PPE 착용 - 진입 허용")
# # (2) 하나라도 미착용
# elif not h or v or m:
#     print("✗ 미착용 항목 있음 - 진입 차단")

# # (3) 착용 개수 세기 : True는 1, False는 0으로 계산된다
# count = h + v + m
# print(f"착용 {count}/3")
# if count == 0:
#     print("PPE 전혀 없음")

# print(bool(0)), bool(""), bool(None)
# print(bool(75), bool("안전"))

# name = ""
# if name:
#     print("이름 있음")
# else:
#     print("이름 없음")

# events = 1
# if events is None:
#     print("아직 아무 이벤트가 없음")
# else:
#     print("이벤트 발생")

# name = input("이름: ").strip()
# if not name:
#     print("이름이 비어있음")
# else:
#     print(f"입력된 이름: {name}")

#  in 연산자로 멤버심 검사
# allowed = ["김안전", "이작업", "박관리"]
# name = input("이름 : ").strip()

# if name is allowed:
#     print(f"{name}님 진입 허용")

#  부정 형태 not in
# forbidden_Zones = ["고압설비실", "A동 옥상"]
# Zone = "A동 옥상"
# if Zone not in forbidden_Zones:
#     print("진입 가능 구역")

# 실습. 허용 목록 기반 출입 검증
# allowed = ["김안전", "이작업", "박관리"]
# restricted = ["A동 옥상", "고압설비실"]

# name = input("이름: ").strip()
# zone = input("구역: ").strip()

# # (1)(2) 명단과 구역 검사
# if name not in allowed:
#     print("✗ 미등록 작업자")
# elif zone in restricted:       #restricted는 제한구역
#     print(f"⚠️ {zone}은 제한 구역 - 별도 허가 필요")
# else:
#     print(f"✓ {name}님 {zone} 진입 허용")

# # (3) 위반 키워드 탐지
# memo = input("현장 메모: ")
# if "파열" or "누출" in memo:
#     print("🚨 긴급 키워드 감지")

#  조건부 표현식(삼항)

# score = 82
# has_helmet = True

# status = "위험" if score >= 70 else "정상" 
# #  한줄로 쓸 때는 : 필요 없음, if먼저 쓰고 앞에 항목 추가

# mark = "V" if has_helmet else "X"
# print(status)
# print(mark)

# 실습. 한 줄 조건문 활용
# score = int(input("점수: "))
# has_helmet = True

# # (1) 단순 변환
# status = "위험" if score >= 70 else "정상"
# print(f"상태: {status}")

# # (2) f-string 안에서
# print(f"헬멧: {'✓' if has_helmet else '✗'}")

# # (3) 1단까지만! 3갈래 이상은 if-elif 가 읽기 쉽다
# level = "높음" if score >= 70 else "낮음"
# print(f"위험도 {level}")

# 실습. 입력값 검증 패턴
# (1) 이름 검증
# name = input("이름: ").strip()
# if not name:
#     print("⚠️ 비어 있음")
# elif len(name) > 10:
#     print(f"⚠️ 너무 김 ({len(name)}자)")
# elif len(name) < 2:
#     print("⚠️ 너무 짧음")
# else:
#     print(f"✓ '{name}' 등록 가능")

# # (2) 카메라 ID 검증 : CAM 으로 시작하는가
# cam = input("카메라 ID: ").strip().upper()
# # if cam.startswith("CAM"):     # 문자열 슬라이스 쓰면 좋음
# if cam[0:3] == "CAM":
#     print(f"✓ {cam} 확인")
# else:
#     print("⚠️ CAM으로 시작해야 함")

# # (3) 점수 범위 검증
# score = int(input("점수 (0-100): "))
# if 0 <= score <= 100:
#     print("✓ 정상 범위")
# else:
#     print("⚠️ 범위 밖 입력")

# 실습. 입력값 받아 출입 허가
# name = input("이름: ").strip()
# has_id = input("출입증? (y/n) ")
# hour = int(input("시각: "))

# allowed = ["김안전", "이작업", "박관리"]
# denial = "" # 처음에는 거부 사유가 없는 상태 (빈칸임)

# if name not in allowed:
#     denial = "미등록"
# elif has_id == "n":
#     denial = "출입증 없음"
# elif not (6 <= hour < 22):
#     denial = "출입 가능 시간 아님"

# if denial:   # denial이 있으면 거부, 없으면 허가
#     print(f"출입거부 - {denial}")
# else:
#     print("출입허가")

#  실습. 점수에 따라 정상/주의/위험 메시지 분기하기
# score = int(input("위험 점수: "))
# grade = "" # 이모지 : window + .


# if score >= 90:
#     grade, action = "매우 위험", "작업 중지" # 변수 연달아 써도 됨
# elif score >= 70:
#     grade, action = "위험", "관리자 호출"
# elif score >= 50:
#     grade, action = "경고", "경고 표시"
# elif score >= 30:
#     grade, action = "주의", "감시 강화"
# else:
#     grade, action = "정상", "작업 진행"

# print(f"{grade} ({score}점 - {action})")

# event_type = "PPE미착용"

# match event_type:
#     case "위험감지":
#         print("위험")
#     case "PPE미착용":
#         print("PPE")
#     case "정상":
#         print("정상")
#     case _:
#         print("알 수 없음")

#  실습. match-case 활용
# grade = input("등급 (A, B, C, D, F): ").upper()

# match grade:
#     case "A" | "B": # | 는 or 조건
#         print("우수")
#     case "C":
#         print("보통")
#     case "D" | "F":
#         print("개선 필요")
#     case _:
#         print("미정")

# event = input("이벤트, (위험감지/PPE미착용/출입증없음/정상)")
# match event:
#     case "위험감지":
#         print("관제실 알림")
#     case "PPE미착용":
#         print("출입 금지")
#     case "출입증없음":
#         print("출입 금지")
#     case _:
#         print("정상 처리")

# zone = input("작업자 (김안전/이작업/박관리)")
# match zone:
#     case "김안전":
#         print("A동으로 이동")
#     case "이작업":
#         print("주차구역으로 이동")
#     case "박관리":
#         print("현장사무실로 이동")
#     case _:
#         print("이동 중지")

#  실습. 시간대와 PPE상태로 작업 가능 여부 분기
# hour = int(input("시각: "))
# helmet = input("헬멧? (y/n)") 
# risk = int(input("위험 점수: "))

# if 9 <= hour < 18:
#     factor = 1.0
# elif 18 <= hour < 22:
#     factor = 1.2
# else:
#     factor = 1.5

# adjusted = risk * factor

# if not helmet:
#     print("입장 거부 : 헬멧 미착용")
# elif adjusted >= 80:
#     print(f"거부: 보정 점수 ({adjusted:.1f})")
# elif adjusted >= 60:
#     print(f"조건부허가: 감독자 동행 ({adjusted:.1f})")
# else:
#     print(f"허가 ({adjusted:.1f})")

#  실습. 작업자 정보 받아 출입
# allowed = ["김안전", "이작업", "박관리"]

# name = input("이름? :").strip()
# hour = int(input("시간 (0~23) :"))
# has_id_card = input("출입증? (y/n)") == "y"
# helmet = input("헬멧? (y/n)") == "y"
# vest = input("안전조끼? (y/n)") == "y"
# risk_score = int(input("위험 점수: "))

# denial = None

# if not name:
#     denial = "이름 없음" # 이름이 없어서 오류값 나와야 함
# elif name not in allowed:
#     denial = "미등록 작업자"
# elif not (6 <= hour < 22):
#     denial = "야간 출입금지"
# elif has_id_card == "n": # not has_id_card :False 있니?
#     denial = "출입증 없음"
# elif not (helmet and vest):
#     denial = "PPE 미착용 - 출입 불가"
# elif risk_score >= 80:
#     denial = f"고위험 구역 {risk_score}점"

# if denial is None:
#     print("출입 허가")
# else:
#     print(f"출입거부 - {denial}")
 
# 실습. 안전모 착용 판정기
name = input("작업자 이름?: ").strip()
helmet = input("안전모? (y/n) : ").strip().lower() == "y" #y가 나오면 True
zone = input("작업 구역 : ").strip()
high_zones = ["고소작업장", "크레인 하부"]

if not name:
    print("이름 없음")
elif helmet:
    print(f"{name} 안전모 착용 - 출입 허가")
elif zone in high_zones:
    print(f"{name} 고위험 구역 진입")
else:
    print(f"{name} 안전모 미착용 - 착용 후 진입")
