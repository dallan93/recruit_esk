import xml.etree.ElementTree as ET


def load_xml(file_path="/home/dougallo/projects/recruit_esk/app/tau.xml"):
    tree = ET.parse(file_path)
    root = tree.getroot()

    print("Game System:", root.attrib.get("name"))

    categories = root.findall(".//unitCategory")

    print(f"Found {len(categories)} unit categories.")

    for c in categories:
        print("Category:", c.attrib['id'], c.attrib['name'])

    units = root.findall(".//profile[@typeName='Unit']")    
    print(f"Found {len(units)} units.")

    for u in units:
        print("Unit:", u.attrib['id'], u.attrib['name'])
    
