import pycolmap,sys,pathlib
base=pathlib.Path(sys.argv[1]); db=base/'db.db'; img=base/'img'; out=base/'sparse'; out.mkdir(exist_ok=True)
if db.exists(): db.unlink()
ro=pycolmap.ImageReaderOptions(); ro.camera_model='SIMPLE_PINHOLE'
pycolmap.extract_features(db,img,camera_mode=pycolmap.CameraMode.SINGLE,reader_options=ro)
import inspect
try:
    po=pycolmap.SequentialPairingOptions(); po.overlap=12; po.loop_detection=False
    pycolmap.match_sequential(db,pairing_options=po)
except Exception as e:
    print('fallback',e); pycolmap.match_sequential(db)
maps=pycolmap.incremental_mapping(db,img,out)
for k,r in maps.items(): print('MODEL',k,r.summary())
