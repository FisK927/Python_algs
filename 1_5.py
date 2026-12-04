import json, csv, os
from itertools import zip_longest


def is_identical_csv(path_old: str, path_new: str) -> bool:
    with open(path_old, encoding="UTF-8") as old, open(path_new,
                                                       encoding="UTF-8") as new:
        read_old = csv.reader(old)
        read_new = csv.reader(new)
        for row1, row2 in zip_longest(read_old, read_new, fillvalue=None):
            if row1 != row2:
                return False
    return True


def to_json(path_csv: str, enc: str) -> list:
    with open(path_csv, encoding=enc) as f:
        return [
            {
                "id": int(empl["id"]),
                "name": empl["name"],
                "age": int(empl["age"]),
                "job": {
                    "position": empl["position"],
                    "salary": int(empl["salary"]),
                },
                "remote": empl["remote"] == "true",
            }
            for empl in csv.DictReader(f)
        ]


def write_json(empls: list, path_json: str, enc: str) -> int:
    with open(path_json, "w", encoding=enc) as f:
        json.dump(empls, f, ensure_ascii=False, indent=4)

    if os.path.getsize(path_json) == 0:
        return 1
    return 0


def from_json(path_json: str, enc: str) -> list:
    with open(path_json, encoding=enc) as f:
        empls_from_json = json.load(f)

    return [
        {
            "id": empl["id"],
            "name": empl["name"],
            "age": empl["age"],
            "position": empl["job"]["position"],
            "salary": empl["job"]["salary"],
            "remote": str(empl["remote"]).lower()
        }
        for empl in empls_from_json
    ]


def write_csv(empls: list, path_csv: str, enc: str) -> int:
    with open(path_csv, "w", encoding=enc,
              newline="") as f:
        empls_to_csv = csv.DictWriter(f, empls[0].keys())
        empls_to_csv.writeheader()
        empls_to_csv.writerows(empls)

    if os.path.getsize(path_csv) == 0:
        return 1
    return 0


if __name__ == "__main__":
    csv_old = "files/employees.csv"
    json_file = "files/employees.json"
    csv_new = "files/employees_restored.csv"

    empls_to_json = to_json(csv_old, "UTF-8")
    if write_json(empls_to_json, json_file, "UTF-8") != 0:
        exit("Файл employees.json оказался пустым")
    empls_list_to_csv = from_json(json_file, "UTF-8")
    if write_csv(empls_list_to_csv, csv_new, "UTF-8") != 0:
        exit("Файл employees_restored.csv оказался пустым")
    if is_identical_csv(csv_old, csv_new):
        print("Файлы совпали!")
    else:
        print("Файлы НЕ совпали")
