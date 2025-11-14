"""
SOAL 2
===============================================================
Tugas: Mencari tekstur gratis (BaseColor, Roughness, dsb)
dan menerapkannya ke seluruh objek pagar yang dibuat pada soal 1.

Script ini melakukan:
1. Mengambil TEXTURE dari path/link GitHub.
2. Membuat material baru.
3. Membuat node-node tekstur (BaseColor, Roughness, Normal).
4. Menghubungkan node ke Principled BSDF.
5. Menerapkan material ke semua objek pagar.
"""

import bpy
import os

# -------------------------
# LETAK FILE TEKSTUR (bisa link GitHub RAW)
# -------------------------
PATH_TEX_BASECOLOR = r"https://raw.githubusercontent.com/USERNAME/REPO/main/Metal_Color.jpg"
PATH_TEX_ROUGHNESS = r"https://raw.githubusercontent.com/USERNAME/REPO/main/Metal_Roughness.jpg"
PATH_TEX_NORMAL = r"https://raw.githubusercontent.com/USERNAME/REPO/main/Metal_Normal.jpg"

# -------------------------
# BIKIN MATERIAL
# -------------------------
mat = bpy.data.materials.new("MetalFence_Mat")
mat.use_nodes = True
nodes = mat.node_tree.nodes
links = mat.node_tree.links

for n in nodes:
    nodes.remove(n)

# Output dan Principled
node_output = nodes.new("ShaderNodeOutputMaterial")
node_output.location = (400, 0)

node_principled = nodes.new("ShaderNodeBsdfPrincipled")
node_principled.location = (0, 0)
links.new(node_principled.outputs["BSDF"], node_output.inputs["Surface"])

# ------------------------------------------
# Fungsi load gambar dari path GitHub
# ------------------------------------------
def add_tex(path, x, y, label, noncolor=False):
    img = bpy.data.images.load(path)
    node = nodes.new("ShaderNodeTexImage")
    node.image = img
    node.location = (x, y)
    node.label = label
    if noncolor:
        node.image.colorspace_settings.name = "Non-Color"
    return node

# BaseColor
tex_base = add_tex(PATH_TEX_BASECOLOR, -400, 300, "BaseColor")
links.new(tex_base.outputs["Color"], node_principled.inputs["Base Color"])

# Roughness
tex_rough = add_tex(PATH_TEX_ROUGHNESS, -400, 100, "Roughness")
links.new(tex_rough.outputs["Color"], node_principled.inputs["Roughness"])

# Normal map
tex_norm = add_tex(PATH_TEX_NORMAL, -400, -150, "NormalMap", noncolor=True)
normal_node = nodes.new("ShaderNodeNormalMap")
normal_node.location = (-150, -150)
links.new(tex_norm.outputs["Color"], normal_node.inputs["Color"])
links.new(normal_node.outputs["Normal"], node_principled.inputs["Normal"])

# -----------------------------------------
# APPLY MATERIAL KE SEMUA PAGAR
# -----------------------------------------
for ob in bpy.data.objects:
    if ob.name.startswith("FenceUnit"):
        if ob.data.materials:
            ob.data.materials[0] = mat
        else:
            ob.data.materials.append(mat)

print("SOAL 2 SELESAI — Tekstur berhasil diterapkan.")
