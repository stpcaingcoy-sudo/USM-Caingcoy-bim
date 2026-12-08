"""IFC tasks using ifcopenshell.  Install with:  pip install ifcopenshell"""
import ifcopenshell

SRC = "AC20-FZK-Haus.ifc"
DST = "AC20-FZK-Haus_renamed.ifc"

# 1. Load file and print schema
model = ifcopenshell.open(SRC)
print("1. Schema:", model.schema)

# 2. IfcStair elements
print("\n2. Stairs:")
for stair in model.by_type("IfcStair"):
    print(f"   #{stair.id()}  {stair.Name}  (GlobalId: {stair.GlobalId})")

# 3. IfcSlab elements
slabs = model.by_type("IfcSlab")
print("\n3. Slabs (original):")
for slab in slabs:
    print(f"   #{slab.id()}  {slab.Name}")

# 4. Rename slabs
for i, slab in enumerate(slabs, start=1):
    slab.Name = f"Renamed_Slab_{i}"
print("\n4. Slabs (renamed):")
for slab in slabs:
    print(f"   #{slab.id()}  {slab.Name}")

# 5. Building storeys
print("\n5. Building storeys:")
for storey in model.by_type("IfcBuildingStorey"):
    print(f"   {storey.Name}: elevation = {storey.Elevation}")

# 6. All unique element types (loop)
print("\n6. Unique element types:")
unique_types = set()
for element in model.by_type("IfcProduct"):
    unique_types.add(element.is_a())
for t in sorted(unique_types):
    print("  ", t)

# 7. Project name
project = model.by_type("IfcProject")[0]
print("\n7. Project name:", project.Name)

# 8. Save
model.write(DST)
print("\n8. Saved:", DST)
