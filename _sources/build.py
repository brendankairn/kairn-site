import os, sys, shutil
OUT = sys.argv[1]; MODE = sys.argv[2]  # MODE: "site" (fichiers complets) ou "artifact" (index sans squelette)
os.makedirs(OUT, exist_ok=True)

PHONE = "06 44 31 10 93"; TEL = "+33644311093"; MAIL = "contact@kairn-finance.fr"
ADDR = "8 mail Jeanne Villepreux-Power, 56100 Lorient"

def ic(path, w=1.8):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'
I = {
 "home": ic('<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>'),
 "pro": ic('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2"/><path d="M3 13h18"/>'),
 "merge": ic('<path d="M6 3v6a6 6 0 006 6h0a6 6 0 006-6V3"/><path d="M12 15v6"/>'),
 "key": ic('<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9"/><path d="M17 6l3 3"/>'),
 "shield": ic('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>'),
 "plus": ic('<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>'),
 "check": ic('<path d="M5 12l5 5L20 7"/>', 2.4),
 "x": ic('<path d="M7 7l10 10M17 7L7 17"/>', 2),
 "clock": ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 "gift": ic('<path d="M4 11h16v9H4z"/><path d="M2 7h20v4H2zM12 7v13"/><path d="M12 7c-2-4-6-3-5 0M12 7c2-4 6-3 5 0"/>'),
 "pin": ic('<path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>'),
 "phone": ic('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>'),
 "euro": ic('<path d="M17 6a7 7 0 100 12"/><path d="M4 10h9M4 14h9"/>'),
 "done": ic('<circle cx="12" cy="12" r="10"/><path d="M7 12l3.5 3.5L17 9"/>', 2),
 "arrow": '<span class="arrow" aria-hidden="true">→</span>',
}
LOGO_FULL = '''<svg class="logo" viewBox="569 207 863 273" role="img" aria-label="KAIRN, experts en financements"><path transform="matrix(1 0 0 1 0 0)" d="M 632.40625 334.769531 L 673.8125 400.121094 L 646.402344 400.121094 L 615.738281 351.875 Z M 632.40625 334.769531 " fill="#5f93a9" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 785.761719 400.257812 L 687.457031 457.011719 L 589.152344 400.257812 L 589.152344 400.121094 L 589.382812 400.121094 L 589.382812 365.03125 L 610.875 343.980469 L 627.539062 326.875 L 667.453125 286.523438 L 638.285156 286.523438 L 589.382812 335.863281 L 589.382812 286.613281 L 687.457031 229.988281 L 785.761719 286.742188 Z M 687.457031 209.175781 L 571.128906 276.339844 L 571.128906 410.664062 L 687.457031 477.824219 L 803.785156 410.664062 L 803.785156 276.339844 Z M 687.457031 209.175781 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 698.277344 344.246094 C 700.484375 337.671875 696.941406 330.550781 690.367188 328.34375 C 683.792969 326.136719 676.671875 329.679688 674.464844 336.257812 C 672.257812 342.832031 675.800781 349.953125 682.378906 352.15625 C 688.953125 354.363281 696.074219 350.820312 698.277344 344.246094 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1036.261719 325.589844 L 1054.167969 289.058594 L 1072.074219 325.589844 Z M 1066.34375 270.972656 L 1041.632812 270.972656 L 1005.765625 345 L 1017.632812 363.730469 L 1017.816406 363.730469 L 1027.128906 344.210938 L 1081.386719 344.210938 L 1090.699219 363.730469 L 1111.828125 363.730469 Z M 1066.34375 270.972656 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 933.660156 317.886719 L 916.109375 335.078125 L 916.109375 363.730469 L 897.484375 363.730469 L 897.484375 270.972656 L 916.109375 270.972656 L 916.109375 311.261719 L 956.039062 270.972656 L 979.855469 270.972656 L 947.265625 303.921875 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1159.636719 363.730469 L 1141.015625 363.730469 L 1141.015625 270.972656 L 1159.636719 270.972656 Z M 1159.636719 363.730469 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1226.25 289.59375 L 1226.25 307.324219 L 1266.71875 307.324219 C 1268.148438 307.324219 1269.699219 307.234375 1271.375 307.054688 C 1273.042969 306.875 1274.65625 306.488281 1276.207031 305.890625 C 1277.757812 305.296875 1279.042969 304.398438 1280.058594 303.207031 C 1281.070312 302.011719 1281.578125 300.402344 1281.578125 298.371094 C 1281.578125 296.222656 1281.101562 294.550781 1280.148438 293.355469 C 1279.191406 292.164062 1278 291.296875 1276.566406 290.761719 C 1275.132812 290.222656 1273.523438 289.894531 1271.730469 289.773438 C 1269.941406 289.660156 1268.269531 289.59375 1266.71875 289.59375 Z M 1266.71875 270.972656 C 1271.015625 270.972656 1275.164062 271.421875 1279.160156 272.316406 C 1283.160156 273.210938 1286.742188 274.707031 1289.90625 276.792969 C 1293.066406 278.882812 1295.574219 281.691406 1297.425781 285.210938 C 1299.277344 288.730469 1300.203125 293.121094 1300.203125 298.371094 C 1300.203125 302.789062 1299.542969 306.550781 1298.230469 309.652344 C 1296.917969 312.757812 1295.21875 315.382812 1293.128906 317.53125 C 1291.039062 319.679688 1288.769531 321.382812 1286.324219 322.632812 C 1283.878906 323.886719 1281.578125 324.933594 1279.429688 325.765625 L 1302.890625 363.730469 L 1279.429688 363.730469 L 1255.972656 325.949219 L 1226.25 325.949219 L 1226.25 363.730469 L 1207.625 363.730469 L 1207.625 270.972656 Z M 1266.71875 270.972656 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 951.242188 310.367188 L 985.050781 363.730469 L 962.667969 363.730469 L 937.632812 324.332031 Z M 951.242188 310.367188 " fill="#5f93a9" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1411.578125 270.972656 L 1411.578125 333.644531 L 1411.222656 333.644531 L 1360.367188 270.972656 L 1341.746094 270.972656 L 1341.746094 333.609375 L 1360.367188 363 L 1360.367188 301.058594 L 1360.726562 301.058594 L 1411.578125 363.730469 L 1430.203125 363.730469 L 1430.203125 270.972656 Z M 1411.578125 270.972656 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 912.753906 389.320312 L 912.753906 392.972656 L 900.261719 392.972656 L 900.261719 396.269531 L 906.859375 396.269531 L 906.859375 399.921875 L 900.261719 399.921875 L 900.261719 403.851562 L 913.175781 403.851562 L 913.175781 407.5 L 896.609375 407.5 L 896.609375 389.320312 Z M 912.753906 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 925.285156 397.675781 L 918.265625 389.320312 L 923.214844 389.320312 L 927.777344 394.902344 L 932.585938 389.320312 L 937.390625 389.320312 L 930.234375 397.675781 L 938.515625 407.5 L 933.601562 407.5 L 927.777344 400.550781 L 921.84375 407.5 L 916.894531 407.5 Z M 925.285156 397.675781 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 948.273438 397.289062 L 955.539062 397.289062 C 955.890625 397.289062 956.238281 397.269531 956.589844 397.234375 C 956.941406 397.199219 957.25 397.105469 957.519531 396.953125 C 957.789062 396.804688 958.011719 396.582031 958.1875 396.289062 C 958.363281 395.996094 958.449219 395.59375 958.449219 395.078125 C 958.449219 394.585938 958.355469 394.199219 958.167969 393.917969 C 957.980469 393.636719 957.75 393.429688 957.464844 393.289062 C 957.1875 393.148438 956.875 393.058594 956.535156 393.023438 C 956.199219 392.988281 955.863281 392.972656 955.539062 392.972656 L 948.273438 392.972656 Z M 955.539062 389.320312 C 956.425781 389.320312 957.269531 389.425781 958.0625 389.636719 C 958.859375 389.847656 959.554688 390.183594 960.152344 390.636719 C 960.75 391.09375 961.222656 391.683594 961.574219 392.410156 C 961.925781 393.136719 962.101562 394.023438 962.101562 395.078125 C 962.101562 396.109375 961.9375 396.988281 961.609375 397.726562 C 961.28125 398.464844 960.824219 399.066406 960.242188 399.535156 C 959.652344 400.003906 958.957031 400.355469 958.152344 400.585938 C 957.34375 400.820312 956.472656 400.9375 955.539062 400.9375 L 948.273438 400.9375 L 948.273438 407.5 L 944.621094 407.5 L 944.621094 389.320312 Z M 955.539062 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 984.914062 389.320312 L 984.914062 392.972656 L 972.417969 392.972656 L 972.417969 396.269531 L 979.019531 396.269531 L 979.019531 399.921875 L 972.417969 399.921875 L 972.417969 403.851562 L 985.332031 403.851562 L 985.332031 407.5 L 968.769531 407.5 L 968.769531 389.320312 Z M 984.914062 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 996.214844 392.972656 L 996.214844 396.445312 L 1004.144531 396.445312 C 1004.425781 396.445312 1004.730469 396.429688 1005.058594 396.394531 C 1005.386719 396.359375 1005.703125 396.28125 1006.003906 396.164062 C 1006.308594 396.046875 1006.5625 395.871094 1006.757812 395.640625 C 1006.957031 395.40625 1007.058594 395.089844 1007.058594 394.691406 C 1007.058594 394.269531 1006.964844 393.941406 1006.777344 393.707031 C 1006.589844 393.476562 1006.355469 393.304688 1006.078125 393.199219 C 1005.796875 393.09375 1005.480469 393.03125 1005.128906 393.007812 C 1004.777344 392.984375 1004.449219 392.972656 1004.144531 392.972656 Z M 1004.144531 389.320312 C 1004.988281 389.320312 1005.800781 389.410156 1006.585938 389.585938 C 1007.371094 389.761719 1008.070312 390.054688 1008.691406 390.460938 C 1009.308594 390.871094 1009.800781 391.421875 1010.164062 392.109375 C 1010.527344 392.800781 1010.710938 393.660156 1010.710938 394.691406 C 1010.710938 395.558594 1010.582031 396.292969 1010.324219 396.902344 C 1010.066406 397.511719 1009.730469 398.023438 1009.324219 398.445312 C 1008.914062 398.867188 1008.46875 399.199219 1007.988281 399.445312 C 1007.511719 399.691406 1007.058594 399.898438 1006.636719 400.0625 L 1011.234375 407.5 L 1006.636719 407.5 L 1002.039062 400.097656 L 996.214844 400.097656 L 996.214844 407.5 L 992.5625 407.5 L 992.5625 389.320312 Z M 1004.144531 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1032.746094 389.320312 L 1032.746094 392.972656 L 1026.046875 392.972656 L 1026.046875 407.5 L 1022.394531 407.5 L 1022.394531 392.972656 L 1015.691406 392.972656 L 1015.691406 389.320312 Z M 1032.746094 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1038.78125 401.640625 C 1040.375 402.667969 1041.929688 403.390625 1043.449219 403.796875 C 1044.972656 404.207031 1046.539062 404.414062 1048.152344 404.414062 C 1048.597656 404.414062 1049.105469 404.378906 1049.679688 404.308594 C 1050.253906 404.238281 1050.792969 404.109375 1051.292969 403.921875 C 1051.796875 403.734375 1052.21875 403.484375 1052.558594 403.167969 C 1052.894531 402.851562 1053.066406 402.4375 1053.066406 401.921875 C 1053.066406 401.546875 1052.980469 401.242188 1052.804688 401.007812 C 1052.628906 400.773438 1052.398438 400.585938 1052.121094 400.445312 C 1051.839844 400.304688 1051.542969 400.199219 1051.222656 400.128906 C 1050.910156 400.0625 1050.609375 400.027344 1050.328125 400.027344 L 1044.890625 399.851562 C 1043.765625 399.828125 1042.789062 399.65625 1041.960938 399.339844 C 1041.128906 399.027344 1040.4375 398.617188 1039.886719 398.113281 C 1039.339844 397.609375 1038.929688 397.03125 1038.660156 396.375 C 1038.390625 395.71875 1038.257812 395.042969 1038.257812 394.339844 C 1038.257812 393.660156 1038.398438 392.988281 1038.679688 392.320312 C 1038.957031 391.65625 1039.425781 391.058594 1040.082031 390.53125 C 1040.734375 390.003906 1041.609375 389.578125 1042.695312 389.25 C 1043.785156 388.921875 1045.148438 388.757812 1046.785156 388.757812 C 1047.976562 388.757812 1049.054688 388.859375 1050.015625 389.058594 C 1050.972656 389.257812 1051.820312 389.484375 1052.558594 389.742188 C 1053.296875 390 1053.910156 390.265625 1054.402344 390.53125 C 1054.890625 390.800781 1055.277344 391.007812 1055.558594 391.148438 L 1053.910156 394.375 C 1053.558594 394.1875 1053.125 393.984375 1052.609375 393.761719 C 1052.09375 393.539062 1051.515625 393.328125 1050.875 393.128906 C 1050.230469 392.929688 1049.523438 392.761719 1048.75 392.621094 C 1047.976562 392.480469 1047.136719 392.410156 1046.222656 392.410156 C 1045.730469 392.410156 1045.234375 392.441406 1044.730469 392.496094 C 1044.226562 392.554688 1043.765625 392.660156 1043.347656 392.8125 C 1042.925781 392.964844 1042.578125 393.175781 1042.308594 393.445312 C 1042.039062 393.714844 1041.90625 394.046875 1041.90625 394.445312 C 1041.90625 394.796875 1042.019531 395.082031 1042.238281 395.304688 C 1042.460938 395.527344 1042.738281 395.707031 1043.0625 395.847656 C 1043.390625 395.988281 1043.742188 396.082031 1044.117188 396.128906 C 1044.492188 396.175781 1044.832031 396.199219 1045.136719 396.199219 L 1049.875 396.375 C 1051.980469 396.421875 1053.648438 396.90625 1054.875 397.832031 C 1056.101562 398.757812 1056.71875 400.175781 1056.71875 402.097656 C 1056.71875 402.914062 1056.554688 403.6875 1056.226562 404.414062 C 1055.898438 405.136719 1055.382812 405.769531 1054.679688 406.308594 C 1053.980469 406.84375 1053.089844 407.273438 1052.011719 407.589844 C 1050.9375 407.90625 1049.648438 408.0625 1048.152344 408.0625 C 1045.671875 408.0625 1043.527344 407.78125 1041.714844 407.21875 C 1039.898438 406.660156 1038.359375 405.886719 1037.097656 404.902344 Z M 1038.78125 401.640625 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1092.761719 389.320312 L 1092.761719 392.972656 L 1080.265625 392.972656 L 1080.265625 396.269531 L 1086.863281 396.269531 L 1086.863281 399.921875 L 1080.265625 399.921875 L 1080.265625 403.851562 L 1093.179688 403.851562 L 1093.179688 407.5 L 1076.617188 407.5 L 1076.617188 389.320312 Z M 1092.761719 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1101.359375 389.320312 L 1105.007812 389.320312 L 1114.976562 401.605469 L 1115.046875 401.605469 L 1115.046875 389.320312 L 1118.699219 389.320312 L 1118.699219 407.5 L 1115.046875 407.5 L 1105.078125 395.21875 L 1105.007812 395.21875 L 1105.007812 407.5 L 1101.359375 407.5 Z M 1101.359375 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1145.929688 407.5 L 1142.28125 407.5 L 1142.28125 389.320312 L 1158.425781 389.320312 L 1158.425781 392.972656 L 1145.929688 392.972656 L 1145.929688 396.269531 L 1152.527344 396.269531 L 1152.527344 399.921875 L 1145.929688 399.921875 Z M 1145.929688 407.5 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1168.988281 407.5 L 1165.339844 407.5 L 1165.339844 389.320312 L 1168.988281 389.320312 Z M 1168.988281 407.5 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1179.34375 389.320312 L 1182.992188 389.320312 L 1192.960938 401.605469 L 1193.03125 401.605469 L 1193.03125 389.320312 L 1196.679688 389.320312 L 1196.679688 407.5 L 1193.03125 407.5 L 1183.0625 395.21875 L 1182.992188 395.21875 L 1182.992188 407.5 L 1179.34375 407.5 Z M 1179.34375 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1210.4375 400.027344 L 1217.457031 400.027344 L 1213.945312 392.867188 Z M 1211.488281 389.320312 L 1216.332031 389.320312 L 1225.246094 407.5 L 1221.105469 407.5 L 1219.28125 403.675781 L 1208.644531 403.675781 L 1206.824219 407.5 L 1202.683594 407.5 Z M 1211.488281 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1231.320312 389.320312 L 1234.96875 389.320312 L 1244.9375 401.605469 L 1245.007812 401.605469 L 1245.007812 389.320312 L 1248.65625 389.320312 L 1248.65625 407.5 L 1245.007812 407.5 L 1235.039062 395.21875 L 1234.96875 395.21875 L 1234.96875 407.5 L 1231.320312 407.5 Z M 1231.320312 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1274.695312 395.394531 C 1274.394531 395.160156 1274.011719 394.867188 1273.554688 394.515625 C 1273.101562 394.164062 1272.566406 393.835938 1271.960938 393.53125 C 1271.351562 393.230469 1270.671875 392.964844 1269.921875 392.742188 C 1269.175781 392.519531 1268.355469 392.410156 1267.464844 392.410156 C 1266.34375 392.410156 1265.34375 392.59375 1264.464844 392.953125 C 1263.589844 393.316406 1262.839844 393.785156 1262.222656 394.359375 C 1261.601562 394.929688 1261.132812 395.585938 1260.816406 396.324219 C 1260.5 397.058594 1260.34375 397.792969 1260.34375 398.515625 C 1260.34375 399.195312 1260.488281 399.886719 1260.78125 400.585938 C 1261.074219 401.289062 1261.53125 401.921875 1262.148438 402.480469 C 1262.769531 403.042969 1263.554688 403.507812 1264.503906 403.867188 C 1265.449219 404.230469 1266.578125 404.410156 1267.890625 404.410156 C 1268.683594 404.410156 1269.460938 404.332031 1270.222656 404.167969 C 1270.980469 404.003906 1271.6875 403.796875 1272.34375 403.554688 C 1273 403.308594 1273.597656 403.03125 1274.136719 402.726562 C 1274.675781 402.425781 1275.128906 402.132812 1275.503906 401.851562 L 1277.152344 405.21875 C 1276.519531 405.6875 1275.808594 406.101562 1275.011719 406.464844 C 1274.21875 406.828125 1273.410156 407.128906 1272.589844 407.359375 C 1271.769531 407.59375 1270.953125 407.769531 1270.132812 407.886719 C 1269.316406 408.003906 1268.554688 408.0625 1267.851562 408.0625 C 1266.332031 408.0625 1264.894531 407.859375 1263.535156 407.449219 C 1262.179688 407.039062 1260.992188 406.425781 1259.976562 405.605469 C 1258.957031 404.789062 1258.15625 403.78125 1257.570312 402.589844 C 1256.984375 401.394531 1256.691406 400.003906 1256.691406 398.410156 C 1256.691406 396.796875 1257.027344 395.386719 1257.691406 394.183594 C 1258.359375 392.976562 1259.21875 391.972656 1260.273438 391.164062 C 1261.328125 390.355469 1262.5 389.753906 1263.800781 389.355469 C 1265.097656 388.960938 1266.378906 388.761719 1267.640625 388.761719 C 1268.8125 388.761719 1269.859375 388.878906 1270.785156 389.109375 C 1271.707031 389.34375 1272.539062 389.632812 1273.273438 389.972656 C 1274.011719 390.308594 1274.667969 390.679688 1275.242188 391.074219 C 1275.8125 391.476562 1276.347656 391.847656 1276.839844 392.199219 Z M 1274.695312 395.394531 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1300.699219 389.320312 L 1300.699219 392.972656 L 1288.207031 392.972656 L 1288.207031 396.269531 L 1294.804688 396.269531 L 1294.804688 399.921875 L 1288.207031 399.921875 L 1288.207031 403.851562 L 1301.121094 403.851562 L 1301.121094 407.5 L 1284.558594 407.5 L 1284.558594 389.320312 Z M 1300.699219 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1312.914062 395.917969 L 1312.84375 395.917969 L 1312.84375 407.5 L 1309.195312 407.5 L 1309.195312 389.320312 L 1312.84375 389.320312 L 1319.230469 398.445312 L 1325.621094 389.320312 L 1329.269531 389.320312 L 1329.269531 407.5 L 1325.621094 407.5 L 1325.621094 395.917969 L 1325.546875 395.917969 L 1319.230469 405.042969 Z M 1312.914062 395.917969 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1355.277344 389.320312 L 1355.277344 392.972656 L 1342.78125 392.972656 L 1342.78125 396.269531 L 1349.378906 396.269531 L 1349.378906 399.921875 L 1342.78125 399.921875 L 1342.78125 403.851562 L 1355.695312 403.851562 L 1355.695312 407.5 L 1339.132812 407.5 L 1339.132812 389.320312 Z M 1355.277344 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1363.875 389.320312 L 1367.523438 389.320312 L 1377.492188 401.605469 L 1377.5625 401.605469 L 1377.5625 389.320312 L 1381.214844 389.320312 L 1381.214844 407.5 L 1377.5625 407.5 L 1367.59375 395.21875 L 1367.523438 395.21875 L 1367.523438 407.5 L 1363.875 407.5 Z M 1363.875 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1405.710938 389.320312 L 1405.710938 392.972656 L 1399.007812 392.972656 L 1399.007812 407.5 L 1395.355469 407.5 L 1395.355469 392.972656 L 1388.652344 392.972656 L 1388.652344 389.320312 Z M 1405.710938 389.320312 " fill="currentColor" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 1411.742188 401.640625 C 1413.335938 402.667969 1414.890625 403.390625 1416.410156 403.796875 C 1417.933594 404.207031 1419.5 404.414062 1421.113281 404.414062 C 1421.558594 404.414062 1422.066406 404.378906 1422.640625 404.308594 C 1423.214844 404.238281 1423.753906 404.109375 1424.253906 403.921875 C 1424.757812 403.734375 1425.179688 403.484375 1425.519531 403.167969 C 1425.855469 402.851562 1426.027344 402.4375 1426.027344 401.921875 C 1426.027344 401.546875 1425.941406 401.242188 1425.765625 401.007812 C 1425.589844 400.773438 1425.359375 400.585938 1425.082031 400.445312 C 1424.800781 400.304688 1424.503906 400.199219 1424.183594 400.128906 C 1423.871094 400.0625 1423.570312 400.027344 1423.289062 400.027344 L 1417.851562 399.851562 C 1416.726562 399.828125 1415.75 399.65625 1414.921875 399.339844 C 1414.089844 399.027344 1413.398438 398.617188 1412.847656 398.113281 C 1412.300781 397.609375 1411.890625 397.03125 1411.621094 396.375 C 1411.351562 395.71875 1411.21875 395.042969 1411.21875 394.339844 C 1411.21875 393.660156 1411.359375 392.988281 1411.640625 392.320312 C 1411.917969 391.65625 1412.386719 391.058594 1413.042969 390.53125 C 1413.695312 390.003906 1414.570312 389.578125 1415.65625 389.25 C 1416.746094 388.921875 1418.109375 388.757812 1419.746094 388.757812 C 1420.9375 388.757812 1422.015625 388.859375 1422.976562 389.058594 C 1423.933594 389.257812 1424.78125 389.484375 1425.519531 389.742188 C 1426.257812 390 1426.871094 390.265625 1427.363281 390.53125 C 1427.851562 390.800781 1428.238281 391.007812 1428.519531 391.148438 L 1426.871094 394.375 C 1426.519531 394.1875 1426.085938 393.984375 1425.570312 393.761719 C 1425.054688 393.539062 1424.476562 393.328125 1423.835938 393.128906 C 1423.191406 392.929688 1422.484375 392.761719 1421.710938 392.621094 C 1420.9375 392.480469 1420.097656 392.410156 1419.183594 392.410156 C 1418.691406 392.410156 1418.195312 392.441406 1417.691406 392.496094 C 1417.1875 392.554688 1416.726562 392.660156 1416.308594 392.8125 C 1415.886719 392.964844 1415.539062 393.175781 1415.269531 393.445312 C 1415 393.714844 1414.867188 394.046875 1414.867188 394.445312 C 1414.867188 394.796875 1414.980469 395.082031 1415.203125 395.304688 C 1415.421875 395.527344 1415.699219 395.707031 1416.023438 395.847656 C 1416.351562 395.988281 1416.703125 396.082031 1417.078125 396.128906 C 1417.453125 396.175781 1417.789062 396.199219 1418.097656 396.199219 L 1422.835938 396.375 C 1424.941406 396.421875 1426.609375 396.90625 1427.835938 397.832031 C 1429.0625 398.757812 1429.679688 400.175781 1429.679688 402.097656 C 1429.679688 402.914062 1429.515625 403.6875 1429.1875 404.414062 C 1428.859375 405.136719 1428.34375 405.769531 1427.640625 406.308594 C 1426.941406 406.84375 1426.050781 407.273438 1424.972656 407.589844 C 1423.898438 407.90625 1422.609375 408.0625 1421.113281 408.0625 C 1418.632812 408.0625 1416.488281 407.78125 1414.675781 407.21875 C 1412.859375 406.660156 1411.320312 405.886719 1410.058594 404.902344 Z M 1411.742188 401.640625 " fill="currentColor" fill-rule="nonzero"/></svg>'''
LOGO = '''<svg viewBox="0 0 100 112" aria-hidden="true"><path d="M50 4l42 24v56L50 108 8 84V28z" fill="none" stroke="currentColor" stroke-width="7"/><path d="M33 34v44" stroke="currentColor" stroke-width="8"/><path d="M33 58l19-22" stroke="currentColor" stroke-width="8"/><path d="M41 60l15 20" stroke="#7091a6" stroke-width="8"/><circle cx="64" cy="48" r="5" fill="currentColor"/></svg>'''
HEXWM = '<svg class="hexwatermark" viewBox="569 207 237 273" aria-hidden="true"><path transform="matrix(1 0 0 1 0 0)" d="M 632.40625 334.769531 L 673.8125 400.121094 L 646.402344 400.121094 L 615.738281 351.875 Z M 632.40625 334.769531 " fill="#fff" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 785.761719 400.257812 L 687.457031 457.011719 L 589.152344 400.257812 L 589.152344 400.121094 L 589.382812 400.121094 L 589.382812 365.03125 L 610.875 343.980469 L 627.539062 326.875 L 667.453125 286.523438 L 638.285156 286.523438 L 589.382812 335.863281 L 589.382812 286.613281 L 687.457031 229.988281 L 785.761719 286.742188 Z M 687.457031 209.175781 L 571.128906 276.339844 L 571.128906 410.664062 L 687.457031 477.824219 L 803.785156 410.664062 L 803.785156 276.339844 Z M 687.457031 209.175781 " fill="#fff" fill-rule="nonzero"/><path transform="matrix(1 0 0 1 0 0)" d="M 698.277344 344.246094 C 700.484375 337.671875 696.941406 330.550781 690.367188 328.34375 C 683.792969 326.136719 676.671875 329.679688 674.464844 336.257812 C 672.257812 342.832031 675.800781 349.953125 682.378906 352.15625 C 688.953125 354.363281 696.074219 350.820312 698.277344 344.246094 " fill="#fff" fill-rule="nonzero"/></svg>'

EXPERTISES = [
 ("credit-immobilier.html","home","Crédit immobilier","Particuliers","Résidence principale, investissement locatif, prêt relais, renégociation. Nous présentons votre dossier à plusieurs banques et négocions taux, assurance et frais.","immo"),
 ("pret-professionnel.html","pro","Prêt professionnel","Professionnels","Création, reprise, locaux, matériel, trésorerie. Un prévisionnel défendable et un dossier présenté aux bons interlocuteurs.","pro"),
 ("rachat-de-credits.html","merge","Regroupement de crédits","Particuliers et pros","Plusieurs crédits réunis en une seule mensualité, adaptée à votre budget. Avec ou sans garantie immobilière.","rachat"),
 ("pret-hypothecaire.html","key","Prêt hypothécaire","Propriétaires","Votre bien finance vos projets sans le vendre : travaux, trésorerie, rachat de soulte, besoin patrimonial.","hypo"),
 ("assurance-emprunteur.html","shield","Assurance de prêt","Tous les emprunteurs","Mêmes garanties, souvent beaucoup moins cher. Changement possible à tout moment depuis la loi Lemoine.","assurance"),
]

NAV = [("index.html","Accueil"),("#exp","Expertises"),("simulateurs.html","Simulateurs"),("cabinet.html","Le cabinet"),("contact.html","Contact")]

def header(active):
    sub = "".join(f'<li><a href="{f}">{t}<small>{tag}</small></a></li>' for f,_,t,tag,_,_ in EXPERTISES)
    sub = sub.replace('</li>','</li><li><a href="pret-terrain-construction.html">Terrain + construction<small>Faire construire</small></a></li>',1)
    sub += '<li><a href="pret-viager-hypothecaire.html">Prêt viager hypothécaire<small>Propriétaires seniors</small></a></li>'
    def a(href,label):
        cur = ' aria-current="page"' if href==active else ''
        return f'<li><a href="{href}"{cur}>{label}</a></li>'
    return f'''<header class="site-header"><div class="wrap nav">
<a class="brand" href="index.html" aria-label="KAIRN, accueil">{LOGO_FULL}</a>
<ul class="menu" id="menu">
<li class="has-sub"><button type="button" aria-expanded="false" aria-haspopup="true">Nos expertises ▾</button><ul class="sub">{sub}</ul></li>
{a("simulateurs.html","Simulateurs")}{a("guides.html","Guides")}{a("cabinet.html","Le cabinet")}{a("cabinet.html#recrutement","Recrutement")}{a("contact.html","Contact")}
</ul>
<div class="nav-cta"><a class="nav-phone num" href="tel:{TEL}">{PHONE}</a><a class="btn btn-light btn-sm" href="contact.html">Étude gratuite</a>
<button class="burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div>
</div></header>'''

def footer():
    exp = "".join(f'<li><a href="{f}">{t}</a></li>' for f,_,t,_,_,_ in EXPERTISES)
    return f'''<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
<div><a class="brand" href="index.html" aria-label="KAIRN, accueil">{LOGO_FULL}</a>
<p style="margin-top:18px;max-width:34ch">Courtier en financement à Lorient. Nous accompagnons particuliers et professionnels en Bretagne et partout en France.</p></div>
<div><h4>Expertises</h4><ul>{exp}<li><a href="pret-terrain-construction.html">Terrain + construction</a></li><li><a href="pret-viager-hypothecaire.html">Prêt viager hypothécaire</a></li></ul></div>
<div><h4>Nos secteurs</h4><ul><li><a href="courtier-lorient.html">Lorient</a></li><li><a href="courtier-pays-de-lorient.html">Pays de Lorient</a></li><li><a href="courtier-lanester.html">Lanester</a></li><li><a href="courtier-hennebont.html">Hennebont</a></li><li><a href="courtier-ploemeur.html">Ploemeur</a></li><li><a href="courtier-vannes.html">Vannes et le golfe</a></li><li><a href="courtier-auray-carnac-quiberon.html">Auray · Carnac · Quiberon</a></li><li><a href="courtier-quimperle.html">Quimperlé</a></li><li><a href="courtier-quimper.html">Quimper</a></li><li><a href="courtier-concarneau.html">Concarneau</a></li><li><a href="courtier-brest.html">Brest</a></li><li><a href="courtier-rennes.html">Rennes</a></li><li><a href="courtier-saint-malo.html">Saint-Malo</a></li><li><a href="courtier-saint-brieuc.html">Saint-Brieuc</a></li><li><a href="courtier-lannion.html">Lannion</a></li><li><a href="courtier-pontivy.html">Pontivy</a></li><li><a href="courtier-languidic.html">Languidic</a></li><li><a href="courtier-ploermel.html">Ploërmel</a></li><li><a href="courtier-morbihan.html">Morbihan</a></li><li><a href="courtier-bretagne.html">Bretagne</a></li></ul></div>
<div><h4>Le cabinet</h4><ul><li><a href="cabinet.html">Qui sommes-nous</a></li><li><a href="cabinet.html#methode">Notre méthode</a></li><li><a href="simulateurs.html">Simulateurs</a></li><li><a href="guides.html">Guides pratiques</a></li><li><a href="partenaires.html">Nos partenaires</a></li><li><a href="avis-clients.html">Avis clients</a></li><li><a href="bmb-financement.html">BMB Financement · site officiel</a></li><li><a href="cabinet.html#recrutement">Recrutement</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Nous joindre</h4><ul><li><a class="num" href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li>{ADDR}</li><li>Lun–jeu 9h–12h / 13h30–18h<br>Ven 9h–12h / 13h30–17h<br>Samedi sur rendez-vous</li>
<li><a href="https://www.linkedin.com/company/119024045/" rel="noopener">LinkedIn</a> · <a href="https://www.facebook.com/KairnFinance" rel="noopener">Facebook</a> · <a href="https://www.instagram.com/kairn_finance/" rel="noopener">Instagram</a></li></ul></div>
</div>
<div class="legal">
<p>KAIRN est le nom commercial de BMB Financement, RCS Lorient 800 090 607. Immatriculé à l'ORIAS sous le n° 14003265 en qualité de courtier en opérations de banque et en services de paiement (COBSP), de mandataire d'intermédiaire en opérations de banque (MIOBSP) et de mandataire d'intermédiaire d'assurance (MIA), vérifiable sur <a href="https://www.orias.fr" rel="noopener">orias.fr</a>.</p>
<p><strong>Aucun versement, de quelque nature que ce soit, ne peut être exigé d'un particulier avant l'obtention d'un ou plusieurs prêts d'argent.</strong> Un crédit vous engage et doit être remboursé. Vérifiez vos capacités de remboursement avant de vous engager. L'emprunteur dispose d'un délai de réflexion de 10 jours pour un crédit immobilier ; la vente est subordonnée à l'obtention du prêt, et si celui-ci n'est pas obtenu, le vendeur doit rembourser les sommes versées.</p>
<p>© 2026 KAIRN — BMB Financement · <a href="mentions-legales.html">Mentions légales</a> · <a href="mentions-legales.html#confidentialite">Confidentialité</a></p>
</div></div></footer>
<button class="callback-fab" type="button" data-callback>{I["phone"].replace('<svg','<svg width="18" height="18"')} Être rappelé</button>
<dialog class="callback" id="callback" aria-labelledby="cb-title"><form class="cb-form" data-form="Rappel" novalidate><div class="form-body">
<button class="cb-close" type="button" data-close aria-label="Fermer">×</button>
<h2 id="cb-title">Être rappelé</h2><p class="fine" style="margin-top:6px">Un expert vous rappelle sous 24 h ouvrées. Gratuit et sans engagement.</p>
<div class="field" style="margin-top:16px"><label for="cb-nom">Nom et prénom</label><input id="cb-nom" name="nom" autocomplete="name" required></div>
<div class="field"><label for="cb-tel">Téléphone</label><input id="cb-tel" name="telephone" type="tel" autocomplete="tel" required></div>
<div class="field"><label for="cb-besoin">Votre projet</label><select id="cb-besoin" name="besoin"><option>Crédit immobilier</option><option>Regroupement de crédits</option><option>Prêt hypothécaire</option><option>Prêt professionnel</option><option>Assurance de prêt</option><option>Autre</option></select></div>
<div class="field"><label for="cb-creneau">Quand ?</label><select id="cb-creneau" name="creneau"><option>Dès que possible</option><option>Le matin (9h–12h)</option><option>L'après-midi (13h30–18h)</option><option>Le samedi</option></select></div>
<input class="hp" name="site_web" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="check"><input type="checkbox" required> J'accepte d'être recontacté par KAIRN au sujet de mon projet. <a href="mentions-legales.html#confidentialite">Données personnelles</a></label>
<button class="btn btn-primary" type="submit" style="margin-top:16px;width:100%;justify-content:center">Me rappeler {I["arrow"]}</button></div>
<div class="done" hidden>{I["done"]}<h3>C'est noté</h3><p class="fine">Un expert KAIRN vous rappelle sous 24 h ouvrées.</p><button class="btn btn-outline" type="button" data-close style="margin-top:14px">Fermer</button></div>
<div class="fail done" hidden><h3>L'envoi n'a pas abouti</h3><p class="fine">Appelez-nous au <span class="num">{PHONE}</span>.</p></div></form></dialog>
<div class="mobile-bar"><a class="btn btn-outline" href="tel:{TEL}">{I["phone"].replace('<svg','<svg width="18" height="18"')} Appeler</a><button class="btn btn-primary" type="button" data-callback>Être rappelé</button></div>'''

def lead_wizard():
    projets = [("immo","home","Achat immobilier"),("rachat","merge","Regrouper mes crédits"),("pro","pro","Projet professionnel"),("hypo","key","Prêt hypothécaire"),("assurance","shield","Assurance de prêt"),("autre","plus","Autre projet")]
    ch = "".join(f'<button type="button" class="choice" data-value="{l}" aria-pressed="false">{I[i]}{l}</button>' for k,i,l in projets)
    montants = ["Moins de 50 000 €","50 000 à 150 000 €","150 000 à 300 000 €","Plus de 300 000 €"]
    mh = "".join(f'<button type="button" class="choice" data-value="{m}" aria-pressed="false">{I["euro"]}{m}</button>' for m in montants)
    return f'''<form class="lead-card" data-wizard novalidate aria-labelledby="lw-t">
<h2 id="lw-t">Étude de financement gratuite</h2>
<p class="sub-title">3 questions, 1 minute. Un expert vous rappelle sous 24 h.</p>
<div class="progress" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="steps-wrap">
<input type="hidden" name="projet"><input type="hidden" name="montant">
<div class="step" data-group="projet"><p class="step-q">Quel est votre projet ?</p><div class="choice-grid">{ch}</div></div>
<div class="step" data-group="montant" hidden><p class="step-q">Quel montant environ ?</p><div class="choice-grid">{mh}</div>
<div class="form-nav"><button type="button" class="linkbtn" data-back>← Retour</button></div></div>
<div class="step" hidden><p class="step-q">Où pouvons-nous vous rappeler ?</p>
<div class="row2"><div class="field"><label for="w-nom">Nom et prénom</label><input id="w-nom" name="nom" autocomplete="name" required></div>
<div class="field"><label for="w-tel">Téléphone</label><input id="w-tel" name="telephone" type="tel" autocomplete="tel" required></div></div>
<div class="field"><label for="w-mail">E-mail</label><input id="w-mail" name="email" type="email" autocomplete="email"></div>
<input class="hp" name="site_web" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="check"><input type="checkbox" id="w-rgpd" required> J'accepte d'être recontacté par KAIRN au sujet de mon projet. <a href="mentions-legales.html#confidentialite">Données personnelles</a></label>
<div class="form-nav"><button type="button" class="linkbtn" data-back>← Retour</button><button class="btn btn-primary" type="submit">Être rappelé {I["arrow"]}</button></div></div>
</div>
<div class="done" hidden>{I["done"]}<h3>Demande bien reçue</h3><p class="fine">Un expert KAIRN vous rappelle sous 24 h ouvrées.</p></div>
<div class="fail done" hidden><h3>L'envoi n'a pas abouti</h3><p class="fine">Appelez-nous au <span class="num">{PHONE}</span> ou écrivez à {MAIL}.</p></div>
<p class="fine">Gratuit et sans engagement. Aucun frais avant l'obtention de votre financement.</p>
</form>'''

def trust_row():
    return f'''<div class="trust"><span>{I["clock"]}Réponse sous 24 h</span><span>{I["gift"]}Étude gratuite</span><span>{I["pin"]}Lorient · Bretagne · France</span><span>{I["shield"]}ORIAS n° 14003265</span></div>'''

def rng(sim,name,label,mn,mx,step,val,fmt="eur"):
    i=f"{sim}-{name}"
    return f'<div class="range"><div class="range-top"><label for="{i}">{label}</label><output for="{i}"></output></div><input type="range" id="{i}" name="{name}" min="{mn}" max="{mx}" step="{step}" value="{val}" data-fmt="{fmt}"></div>'

def sim_capacite(p="cap"):
    return f'''<div class="sim" data-sim="capacite"><div class="sim-inputs">
{rng(p,"revenus","Revenus nets du foyer / mois",1500,15000,100,4500)}
{rng(p,"charges","Crédits en cours / mois",0,3000,50,300)}
{rng(p,"apport","Apport personnel",0,200000,1000,30000)}
{rng(p,"duree","Durée du prêt",10,25,1,25,"ans")}
{rng(p,"taux","Taux indicatif (hors assurance)",2,5,0.05,3.3,"pct2")}
</div><div class="sim-out"><span class="out-label">Budget total estimé</span><span class="big" data-out="projet">–</span>
<div class="out-lines"><div>Montant empruntable<b data-out="capital">–</b></div><div>Mensualité maximale<b data-out="mensualite" data-fmt="eurm">–</b></div><div>Taux d'endettement<b data-out="endettement" data-fmt="pct1">–</b></div></div>
<p class="fine">Calcul indicatif sur la règle des 35 % d'endettement, hors assurance et frais. Votre étude personnalisée tient compte du reste à vivre, de votre profil et des conditions de chaque banque.</p>
<a class="btn btn-light" href="contact.html#immo">Faire valider mon budget {I["arrow"]}</a></div></div>'''

def sim_rachat(p="rac"):
    return f'''<div class="sim" data-sim="rachat"><div class="sim-inputs">
{rng(p,"avant","Total de vos mensualités actuelles",200,5000,10,1480,"eurm")}
{rng(p,"crd","Capital restant dû, tous crédits",5000,300000,1000,62000)}
{rng(p,"treso","Trésorerie ou projet à ajouter",0,50000,1000,0)}
{rng(p,"duree","Nouvelle durée",3,25,1,10,"ans")}
{rng(p,"taux","Taux indicatif",3,9,0.1,5.5,"pct1")}
</div><div class="sim-out"><span class="out-label">Exemple de regroupement</span>
<div class="ba"><div class="ba-box"><small>Avant</small><b data-out="avant" data-fmt="eurm">–</b><span>plusieurs crédits</span></div><span class="ba-arrow" aria-hidden="true">→</span><div class="ba-box after"><small>Après</small><b data-out="apres" data-fmt="eurm">–</b><span>une seule mensualité</span></div></div>
<span class="delta">Budget libéré : <span data-out="gain" data-fmt="eurm">–</span></span>
<div class="out-lines"><div>Baisse de mensualité<b data-out="baisse" data-fmt="pct1">–</b></div><div>Montant regroupé<b data-out="total">–</b></div></div>
<p class="fine">Simulation indicative, hors assurance et frais. Allonger la durée réduit la mensualité mais peut augmenter le coût total du crédit. Un crédit vous engage et doit être remboursé.</p>
<a class="btn btn-light" href="contact.html#rachat">Étudier mon regroupement {I["arrow"]}</a></div></div>'''

def sim_assurance(p="ass"):
    return f'''<div class="sim" data-sim="assurance"><div class="sim-inputs">
{rng(p,"capital","Capital emprunté",50000,800000,5000,250000)}
{rng(p,"duree","Durée restante",5,25,1,20,"ans")}
{rng(p,"tauxActuel","Taux de votre assurance actuelle",0.1,0.6,0.01,0.34,"pct2")}
{rng(p,"tauxDelegation","Taux d'un contrat délégué",0.05,0.4,0.01,0.12,"pct2")}
</div><div class="sim-out"><span class="out-label">Économie estimée</span><span class="big" data-out="total">–</span>
<div class="out-lines"><div>Soit par mois<b data-out="mois" data-fmt="eurm">–</b></div><div>Coût avec le contrat actuel<b data-out="actuel">–</b></div><div>Coût avec délégation<b data-out="delegation">–</b></div></div>
<p class="fine">Estimation sur capital initial, indicative. Le taux d'un contrat délégué dépend de votre âge, de votre santé et des garanties exigées par votre banque, qui doivent rester équivalentes.</p>
<a class="btn btn-light" href="contact.html#assurance">Recevoir mon calcul gratuit {I["arrow"]}</a></div></div>'''

def sim_hypo(p="hyp"):
    return f'''<div class="sim" data-sim="hypothecaire"><div class="sim-inputs">
{rng(p,"valeur","Valeur du ou des biens en garantie",80000,3000000,10000,320000)}
{rng(p,"crd","Crédit restant sur ces biens",0,1500000,5000,40000)}
{rng(p,"duree","Durée souhaitée",5,25,1,15,"ans")}
{rng(p,"taux","Taux indicatif",3,8,0.1,4.8,"pct1")}
</div><div class="sim-out"><span class="out-label">Montant mobilisable estimé</span><span class="big" data-out="mobilisable">–</span>
<div class="out-lines"><div>Mensualité correspondante<b data-out="mensualite" data-fmt="eurm">–</b></div><div>Quotité retenue<b>jusqu'à 70 % de la valeur</b></div></div>
<p class="fine">Estimation indicative, calculée au maximum de 70 % : selon la situation et la nature du bien, la quotité peut être plus basse. La valeur retenue par le prêteur et votre capacité de remboursement déterminent le montant final.</p>
<a class="btn btn-light" href="contact.html#hypo">Étudier mon prêt hypothécaire {I["arrow"]}</a></div></div>'''

def sim_pro(p="pro"):
    return f'''<div class="sim" data-sim="pro"><div class="sim-inputs">
{rng(p,"montant","Montant à financer",10000,1500000,5000,150000)}
{rng(p,"duree","Durée",2,20,1,7,"ans")}
{rng(p,"taux","Taux indicatif",3,8,0.1,4.6,"pct1")}
</div><div class="sim-out"><span class="out-label">Mensualité estimée</span><span class="big" data-out="mensualite" data-fmt="eurm">–</span>
<div class="out-lines"><div>Coût des intérêts<b data-out="cout">–</b></div></div>
<p class="fine">Calcul indicatif hors assurance, garanties et frais de dossier. Le taux dépend du projet, de l'apport et des garanties proposées.</p>
<a class="btn btn-light" href="contact.html#pro">Présenter mon projet {I["arrow"]}</a></div></div>'''

def sim_lead(p, label):
    return f'''<form class="sim-lead" data-form="Simulation · {label}" data-sim-src="{p}" novalidate><div class="form-body">
<div class="sim-lead-text"><b>Recevez votre étude détaillée</b><span>Un expert reprend votre simulation avec vos vrais chiffres et vous rappelle sous 24 h ouvrées. Gratuit.</span></div>
<div class="sim-lead-fields"><input name="nom" placeholder="Nom et prénom" autocomplete="name" aria-label="Nom et prénom" required><input name="telephone" type="tel" placeholder="Téléphone" autocomplete="tel" aria-label="Téléphone" required>
<input type="hidden" name="besoin" value="{label}"><input type="hidden" name="message" value=""><input class="hp" name="site_web" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="btn btn-primary" type="submit">Être rappelé {I["arrow"]}</button></div>
<label class="check"><input type="checkbox" required> J'accepte d'être recontacté par KAIRN au sujet de mon projet. <a href="mentions-legales.html#confidentialite">Données personnelles</a></label></div>
<div class="done" hidden>{I["done"]}<div><b>C'est noté.</b> Un expert vous rappelle sous 24 h ouvrées avec votre étude.</div></div><div class="fail done" hidden><div>L'envoi n'a pas abouti. Appelez-nous au <span class="num">{PHONE}</span>.</div></div></form>'''

def _with_lead(fn, label):
    def w(p=None):
        p = p or fn.__defaults__[0]
        return f'<div class="sim-wrap" id="sw-{p}">' + fn(p) + sim_lead(p, label) + '</div>'
    return w
sim_capacite = _with_lead(sim_capacite, "Capacité d'emprunt")
sim_rachat = _with_lead(sim_rachat, "Regroupement de crédits")
sim_assurance = _with_lead(sim_assurance, "Assurance de prêt")
sim_hypo = _with_lead(sim_hypo, "Prêt hypothécaire")
sim_pro = _with_lead(sim_pro, "Prêt professionnel")

def stats():
    return '''<div class="stats"><div class="stat"><b>2 200</b><span>dossiers financés</span></div><div class="stat"><b>94 %</b><span>de taux d'accord</span></div><div class="stat"><b>+20</b><span>partenaires bancaires</span></div><div class="stat"><b>15 ans</b><span>d'expertise du courtage</span></div></div>'''

def cta_band(title="Votre projet mérite une vraie étude", text="Un expert analyse votre situation et vous rappelle sous 24 h. C'est gratuit, et vous ne payez nos honoraires qu'une fois votre financement obtenu."):
    return f'''<section class="section"><div class="wrap"><div class="cta-band dark">{HEXWM}<div style="position:relative"><h2>{title}</h2><p class="lead" style="margin-top:12px">{text}</p></div>
<div class="actions" style="position:relative"><a class="btn btn-light" href="contact.html">Demander mon étude {I["arrow"]}</a><a class="btn btn-ghost num" href="tel:{TEL}">{PHONE}</a></div></div></div></section>'''

def faq(items):
    return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items) + '</div>'

def ticks(items):
    return '<ul class="ticks">' + "".join(f'<li>{I["check"]}<div><b>{b}</b><span>{s}</span></div></li>' for b,s in items) + '</ul>'

def page_hero(crumb, eyebrow, title, lead, extra=""):
    return f'''<section class="dark page-hero">{HEXWM}<div class="wrap"><p class="crumbs"><a href="index.html">Accueil</a> / {crumb}</p>
<span class="eyebrow">{eyebrow}</span><h1 style="margin-top:14px;max-width:20ch">{title}</h1><p class="lead" style="margin-top:18px">{lead}</p>
<div class="hero-actions"><a class="btn btn-light" href="contact.html">Demander mon étude gratuite {I["arrow"]}</a><a class="btn btn-ghost num" href="tel:{TEL}">{PHONE}</a></div>{trust_row()}{extra}</div></section>'''

REVIEWS = '''<div class="reviews">
<article class="review"><div class="stars" aria-label="5 étoiles sur 5">★★★★★</div><p>J’ai fait appel à Kairn pour financer mon projet immobilier et je ne peux que saluer la qualité de leur travail. En plus d'un grand professionnalisme et d'une rigueur rassurante dans le montage du dossier, j'ai particulièrement apprécié la disponibilité et l'extrême réactivité dans les échanges. Un vrai suivi personnalisé qui fait toute la différence dans un projet de vie.</p><footer><b>Benjamin T.</b>Projet immobilier · septembre 2026 · Avis Google</footer></article>
<article class="review"><div class="stars" aria-label="5 étoiles sur 5">★★★★★</div><p>J'ai refait appel au cabinet 9 ans après pour un autre achat immobilier ! J'ai pu retrouver une seconde fois Valérie Le Barber, je lui suis très reconnaissante pour la qualité de l'accompagnement qu'elle a pu m'apporter tout au long du projet. L'équipe reste très disponible, je ne peux que recommander de passer par eux.</p><footer><b>Emmanuelle J.</b>Achat immobilier · avril 2026 · Avis Google</footer></article>
<article class="review"><div class="stars" aria-label="5 étoiles sur 5">★★★★★</div><p>Un immense merci à Solen pour son accompagnement tout au long de mon premier achat immobilier. Toujours disponible, réactive et à l'écoute, elle a su me guider et me conseiller à chaque étape avec professionnalisme et bienveillance. Je recommande les yeux fermés !</p><footer><b>Loann C.</b>Premier achat · juin 2026 · Avis Google</footer></article>
<article class="review"><div class="stars" aria-label="5 étoiles sur 5">★★★★★</div><p>Pour un premier achat immobilier, je suis vraiment contente d’avoir pu compter sur Maxime Hellec. Il a été présent du début à la fin, toujours joignable quand j’avais une question ou un doute, et surtout très investi dans mon dossier. Il a su rendre les choses beaucoup plus simples et moins stressantes.</p><footer><b>Chloé L.</b>Premier achat · avril 2026 · Avis Google</footer></article>
<article class="review"><div class="stars" aria-label="5 étoiles sur 5">★★★★★</div><p>Moi et mon mari nous sommes plus que satisfaits d'avoir mis notre projet immobilier entre les mains de Solen Rojouant de l'agence Kairn ! Elle est d'une efficacité inégalable avec une grande écoute et des conseils qui nous ont amené à concrétiser ce projet de famille sans complication.</p><footer><b>Delphine D.</b>Projet immobilier · juillet 2026 · Avis Google</footer></article>
<article class="review"><div class="stars" aria-label="5 étoiles sur 5">★★★★★</div><p>Merci beaucoup à Maxime Hellec qui nous a accompagnés dans notre acquisition malgré un dossier difficile. Très professionnel et à l'écoute. Nous n'hésiterons pas à le rappeler pour un prochain projet immobilier et le recommandons !</p><footer><b>Charlotte G.</b>Acquisition · juillet 2026 · Avis Google</footer></article>
</div>'''

def schema():
    return org_schema()

def local_schema(fname, z):
    import json
    d={"@context":"https://schema.org","@graph":[
      {"@type":"FinancialService","name":"KAIRN","url":"https://kairn-finance.com/"+fname,"telephone":"+33 6 44 31 10 93","priceRange":"Étude gratuite",
       "address":{"@type":"PostalAddress","streetAddress":"8 mail Jeanne Villepreux-Power","postalCode":"56100","addressLocality":"Lorient","addressCountry":"FR"},
       "areaServed":[c.strip().rstrip(".") for c in z["communes"].split(",")][:15],"parentOrganization":{"@type":"Organization","name":"KAIRN","url":"https://kairn-finance.com/"}},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":"https://kairn-finance.com/"},{"@type":"ListItem","position":2,"name":"Courtier "+z["court"],"item":"https://kairn-finance.com/"+fname}]}]}
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'

PLAUSIBLE = """
<script async src="https://plausible.io/js/pa-kT_0ZrYVv4dmbmY-3S5dY.js"></script>
<script>window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};plausible.init()</script>"""

def page(fname, title, desc, body, active=None, local=None, extra_head=""):
    if en_bref(fname):
        i = body.find("</section>") + len("</section>")
        body = body[:i] + en_bref(fname) + body[i:]
    head = f'''<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="canonical" href="https://kairn-finance.com/{'' if fname=='index.html' else fname}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:locale" content="fr_FR">
<meta property="og:url" content="https://kairn-finance.com/{'' if fname=='index.html' else fname}"><meta property="og:site_name" content="KAIRN"><meta property="og:image" content="https://kairn-finance.com/og-kairn.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="KAIRN, experts en financements"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Montserrat:wght@600;700;800&display=swap">
<link rel="icon" href="favicon.ico" sizes="48x48"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="style.css">{PLAUSIBLE if MODE=="site" else ""}{schema() if fname=="index.html" else ""}{local_schema(fname, local) if local else ""}{extra_head}'''
    content = f'{header(active or fname)}<main>{body}</main>{footer()}{'<script>window.KAIRN_FORM_ENDPOINT="envoi.php";</script>' if MODE=='site' else ''}<script src="main.js"></script>'
    if MODE=="artifact" and fname=="index.html":
        html = head + "\n" + content
    else:
        html = f'<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n{head}\n</head>\n<body>\n{content}\n</body>\n</html>\n'
    import re
    html = re.sub(r' ([?!])(?=[\s<])', r'&nbsp;\1', html)
    open(os.path.join(OUT,fname),"w").write(html)

exec(open(os.path.join(os.path.dirname(__file__) or ".","ia.py")).read())
exec(open(os.path.join(os.path.dirname(__file__) or ".","metier_villes.py")).read())
exec(open(os.path.join(os.path.dirname(__file__) or ".","pages.py")).read())
exec(open(os.path.join(os.path.dirname(__file__) or ".","locales.py")).read())
exec(open(os.path.join(os.path.dirname(__file__) or ".","guides.py")).read())
exec(open(os.path.join(os.path.dirname(__file__) or ".","hypo_villes.py")).read())
exec(open(os.path.join(os.path.dirname(__file__) or ".","equipe.py")).read())
for f in ["style.css","main.js"] + (["envoi.php"] if MODE=="site" else []):
    shutil.copy(f, OUT)

if MODE=="site":
    import datetime
    import re as _re, subprocess as _sp
    today=datetime.date.today().isoformat()
    # lastmod = vraie date de modification : on garde la date précédente si la page n'a pas changé depuis le dernier commit
    _old={}
    try:
        for loc,lm in _re.findall(r"<loc>https://kairn-finance.com/([^<]*)</loc><lastmod>([^<]*)</lastmod>",open(os.path.join(OUT,"sitemap.xml")).read()):
            _old[loc or "index.html"]=lm
    except OSError: pass
    def lastmod(p):
        try:
            changed=_sp.run(["git","-C",OUT,"diff","--quiet","HEAD","--",p]).returncode!=0
            tracked=_sp.run(["git","-C",OUT,"ls-files","--error-unmatch",p],capture_output=True).returncode==0
        except OSError:
            return today
        if changed or not tracked: return today
        if p in _old and _old[p]!=today: return _old[p]
        d=_sp.run(["git","-C",OUT,"log","-1","--format=%cs","--",p],capture_output=True,text=True).stdout.strip()
        return d or today
    pages=["index.html","credit-immobilier.html","pret-terrain-construction.html","pret-professionnel.html","rachat-de-credits.html","pret-hypothecaire.html","pret-viager-hypothecaire.html","assurance-emprunteur.html","simulateurs.html","simulateur-pret-hypothecaire.html","cas-clients-pret-hypothecaire.html","cabinet.html","partenaires.html","avis-clients.html","bmb-financement.html","contact.html","mentions-legales.html"]+[z["f"] for z in ZONES]+[v["f"] for v in HYPO_VILLES]+["pret-hypothecaire-bretagne.html"]+[v["f"] for v in RAC_VILLES+PRO_VILLES+CONS_VILLES]+[conseiller_url(c["slug"]) for c in CONSEILLERS]+["guides.html"]+[g["f"] for g in GUIDES]
    urls="".join(f"  <url><loc>https://kairn-finance.com/{'' if p=='index.html' else p}</loc><lastmod>{lastmod(p)}</lastmod></url>\n" for p in pages)
    open(os.path.join(OUT,"sitemap.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    _bots=["GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","Claude-SearchBot","Claude-User","PerplexityBot","Perplexity-User","Google-Extended","Bingbot","Applebot","Applebot-Extended","MistralAI-User","DuckAssistBot"]
    open(os.path.join(OUT,"robots.txt"),"w").write("User-agent: *\nDisallow: /_sources/\nDisallow: /envoi.php\n\n# Assistants et moteurs IA : bienvenus\n"+"".join(f"User-agent: {x}\n" for x in _bots)+"Allow: /\nDisallow: /_sources/\nDisallow: /envoi.php\n\nSitemap: https://kairn-finance.com/sitemap.xml\n")
    _known={"courtier-lorient.html","courtier-morbihan.html","courtier-bretagne.html"}
    _llms=LLMS_TXT+"".join(f"- [Courtier en financement · {z['court']}](https://kairn-finance.com/{z['f']})\n" for z in ZONES if z["f"] not in _known)
    _llms+="\n## Prêt hypothécaire partout en France\n\n"+"".join(f"- [Prêt hypothécaire à {v['ville']}](https://kairn-finance.com/{v['f']})\n" for v in HYPO_VILLES)
    _llms+="\n## Regroupement de crédits et prêt professionnel par ville\n\n"+"".join(f"- [Regroupement de crédits à {v['ville']}](https://kairn-finance.com/{v['f']})\n" for v in RAC_VILLES)+"".join(f"- [Prêt professionnel à {v['ville']}](https://kairn-finance.com/{v['f']})\n" for v in PRO_VILLES)+"".join(f"- [Faire construire à {v['ville']}](https://kairn-finance.com/{v['f']})\n" for v in CONS_VILLES)
    _llms+="\n## L'équipe\n\n"+"".join(f"- [{c['nom']}, {c['titre'].lower()}](https://kairn-finance.com/{conseiller_url(c['slug'])})\n" for c in CONSEILLERS)
    _llms+="\n## Guides\n\n- [Tous nos guides](https://kairn-finance.com/guides.html)\n"+"".join(f"- [{g['court']}](https://kairn-finance.com/{g['f']})\n" for g in GUIDES)
    _llms+="\n## Outils\n\n- [Simulateurs de crédit](https://kairn-finance.com/simulateurs.html) : capacité d'emprunt, regroupement de crédits, prêt hypothécaire, prêt professionnel, assurance de prêt.\n- [Simulateur de prêt hypothécaire](https://kairn-finance.com/simulateur-pret-hypothecaire.html) : montant mobilisable grâce à un ou plusieurs biens, jusqu'à 70 % de leur valeur selon leur situation et leur nature.\n- [Cas clients prêt hypothécaire](https://kairn-finance.com/cas-clients-pret-hypothecaire.html) : environ 1 M€ de droits de succession financés avec 2 biens sur 8 en garantie ; environ 700 000 € de compte courant d'associé de SCI refinancés sur 20 ans.\n"
    open(os.path.join(OUT,"llms.txt"),"w").write(_llms)
    import re as _re, html as _html
    def _txt(p):
        h=open(os.path.join(OUT,p),encoding="utf-8").read()
        m=_re.search(r"<main[^>]*>(.*?)</main>",h,_re.S)
        h=m.group(1) if m else h
        h=_re.sub(r"<(script|style|svg|form)[^>]*>.*?</\1>","",h,flags=_re.S)
        h=_re.sub(r"<h([1-3])[^>]*>",lambda k:"\n\n"+"#"*(int(k.group(1))+1)+" ",h)
        h=_re.sub(r"</(p|li|h[1-6]|tr|div|section)>","\n",h)
        h=_re.sub(r"<[^>]+>"," ",h); h=_html.unescape(h)
        h=_re.sub(r"[ \t\u00a0]+"," ",h); h=_re.sub(r"\n\s*\n+","\n\n",h)
        return h.strip()
    _full=["index.html","credit-immobilier.html","pret-terrain-construction.html","pret-professionnel.html","rachat-de-credits.html","pret-hypothecaire.html","pret-viager-hypothecaire.html","assurance-emprunteur.html","cabinet.html","avis-clients.html","cas-clients-pret-hypothecaire.html","courtier-lorient.html","guide-choisir-courtier-lorient.html","guide-choisir-courtier-pret-hypothecaire.html","guide-choisir-courtier-regroupement-credits.html","guide-choisir-courtier-pret-professionnel.html","guide-courtier-ou-banque.html","guide-cout-courtier-credit.html"]
    open(os.path.join(OUT,"llms-full.txt"),"w").write(LLMS_TXT.split("\n## ")[0].strip()+"\n\nTexte intégral des pages principales du site kairn-finance.com.\n"+"".join(f"\n\n---\n\n# https://kairn-finance.com/{'' if p=='index.html' else p}\n\n{_txt(p)}\n" for p in _full))
for _f in ["favicon.svg","favicon.ico","favicon-48.png","favicon-96.png","favicon-192.png","favicon-512.png","apple-touch-icon.png"]: shutil.copy(_f, OUT)
