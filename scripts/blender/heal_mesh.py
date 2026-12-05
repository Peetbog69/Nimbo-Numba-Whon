import bpy
import bmesh

def heal_mesh(blend_path, obj_name="mesh1"):
    bpy.ops.wm.open_mainfile(filepath=blend_path)
    obj = bpy.data.objects.get(obj_name)
    if not obj:
        raise ValueError(f"Object {obj_name} not found")
        
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    
    # Weld opposing boundary edges
    boundary_verts = list({v for e in bm.edges if e.is_boundary for v in e.verts})
    bmesh.ops.remove_doubles(bm, verts=boundary_verts, dist=0.012)
    
    # Fill micro-holes
    bm.edges.ensure_lookup_table()
    remaining = [e for e in bm.edges if e.is_boundary]
    bmesh.ops.holes_fill(bm, edges=remaining, sides=4)
    
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    
    bpy.ops.wm.save_mainfile()
    print("Mesh successfully healed and saved!")

if __name__ == "__main__":
    heal_mesh("/Users/homefoldz/Desktop/Nimbo_Models/nimbo_bikini_redhead/nimbo_masterpiece_artist.blend")
