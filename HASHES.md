# HASHES: pinned originals and scrubbed release copies

## In plain words
Each shipped file is a scrubbed copy of a lab original (see scrub.py: paths made repository-relative, the Singular
call made configurable, lab-internal words neutralised; nothing else). The pinned sha256 is the hash recorded for the
original before the run (in the seal ledger, see LEDGER-EXCERPT.md, or in PAPER.md Section 9). The original sha256 is
the lab file at staging; where a pin exists, it equals the pin. The release sha256 is the hash of the file in code/.
Where original and release hashes are equal, scrub.py changed nothing in that file. scrub.py was run once with three
--neutral replacements given on the command line and not stored (a personal name in one referee note, an assistant
product name in one referee header, an unfinished-work marker in PROOF-SNAP.md); CRLF files keep CRLF.

- scrub.py sha256: `910359eb983b60758b704808469dab884bd8334596622f3b14cf98c4cbec5888` (ship list extended in the final release round by PROOF-GAP3-v2.md and
  PROOF-GAP3-v3.md; those two files were scrubbed with this version, all other copies are unchanged)
- files: 193; with a pinned hash: 49; pin equals original at staging: 49/49; unchanged by scrub.py: 123;
  edited after scrubbing: 1 (theory/gap3-proof/PROOF-GAP3-v4.md, unpinned; see PATCHES.md)

| release path (under code/) | pinned sha256 (source) | original sha256 at staging | release sha256 |
|---|---|---|---|
| theory/mirror-proof/PROOF-MIRROR.md | - (unpinned) | a90b997a64033d76cf8deb5ff9b859c04a3fd7de466c4aaa66bd870c6f9e3bfe | 4365cc1d6ed7680f59cdaef3d1729cdf15b3d41c2fd7bc4447ab88b453a847f7 |
| theory/mirror-proof/REFEREE-MIRROR-1.md | - (unpinned) | b7d94b19c30c8534b08e0323755c88c0141a82adf1ff6f121fd90cff2b609c81 | 3e4415fde36336656cbee2f41a884b614db8736f0ca8bf87eabc9273855ec1c7 |
| theory/mirror-proof/check_mirror.py | 26209b0ab294fd99c3de37238fbe039e99d99af0e278dacaeb530dbbc1828d28 (PAPER Sec. 9 (hash as shipped, not ledger-pinned)) | = pin | c83ff1d6571e1787bd4b07e409a6bd0bc5658a62013f1fc4dfd8667f7bbcb99e |
| theory/mirror-proof/check_conj_odd_invariant.py | 08ad886f520cb3a59f951e6eadecc25a21179c13935c493e62ea3c68129d262d (PAPER Sec. 9 (hash as shipped, not ledger-pinned)) | = pin | = original |
| theory/gap3-proof/PROOF-GAP3-v4.md | - (unpinned) | b7af39d15f1f2fb17cfa6473d4d585f9283121a70e299b813386ac5a2663471b | b70f1b4c84de0c318d973d416761136ae77a304ef4c5c3896de08ff378644aac (scrubbed copy a1902c7db6727d6e770ea6348ec95e89d661235f5ca1661454d610cc0534dd9e, then edited; PATCHES.md) |
| theory/gap3-proof/PROOF-GAP3-v2.md | - (unpinned) | e2c6b8328b28e5567c9fe309bee5ed982929951f7cd1ea2e7d3e716787dcb525 | 0ddc0fea5a2757a21dcf4486f7546a2efeb90a575739ed8e64b9f9e626c7d06f |
| theory/gap3-proof/PROOF-GAP3-v3.md | - (unpinned) | 1b1976642b1155e50ae9b60c110919832b48a2ba5345d7460121bceb447700b8 | 3f2b748c80f09bbc847d737d8feb4417f8d7463a94452bbf126c72d997db188d |
| theory/gap3-proof/NOTE.md | - (unpinned) | 245bb8e32d8c485fe89158a367168e7e5b705be39c8491787c12b57093fb1566 | 3924a1fae165eff9f4288073ecf2549b763f57f57a2afb763f4d89f43aaa9f52 |
| theory/gap3-proof/DERIV-QUTRIT.md | - (unpinned) | ef3ffc082b6de9d4e044882f8c384c7b8b9fbe3fee8978929ca536307f7494ef | ea66b8776954b9fc230b2dad6e854951d67eef1757bfdfdccdaa56a8b5286c5b |
| theory/gap3-proof/REFEREE-GAP3-1.md | - (unpinned) | 28fdc34c333b426ff5b815af32ef2474af0cb51f38ea0f710762299beb1c76f4 | fd818263ed085f4a6b76ce2d35875b5a9c9e2c3e3b0d874bfba22fb3d0268993 |
| theory/gap3-proof/REFEREE-GAP3-2.md | - (unpinned) | 622b7bc172f83c681b4a74b35144515dff42427e315002b08a48cf8000df145f | fd1d2bb139091f9deb661bcc635e8cdc665f41e7d558d57942751405be8648bb |
| theory/gap3-proof/REPORT-C3FIN.md | - (unpinned) | 15938d7d573276811033d6f96520c95a830515b13f2cb513f3b9007e31ac5a54 | 6fc6ed0d3627ee7cafd1a93dc96ce9e0bc0ff5efb57dafd4a53105504ae4bdcd |
| theory/snap-proof/PROOF-SNAP.md | - (unpinned) | 005daf492d0dd9c403a51c3253f6578908ebee7e5cd4aed1487af4a3df4c28ac | 633af3dbdcbe91a0deecda633b4d257ca0a5e954a6d1e8bf7ea6a2f8cb81d29c |
| theory/snap-proof/jacobian_rank_check.py | - (unpinned) | 5b19e4ae7d270694fa982310bb3ac2007cc3cd3c69425fc72b4d2570ed808f00 | = original |
| theory/BAR-MIRROR.md | 55ca781f009c67fcf423a7421704d99292816cbfe2617c87cc51773708a2b400 (ledger l.1446 seal 0480214231) | = pin | 9472c449be5fe92358e38162e73f1b442c5b6a02bfb2a997d93d0c43c45b8e05 |
| theory/BAR-MIRROR-AMEND1.md | dad1459ec2fbb564a20df37216af28b0dd2af79330f404664d6444cc56b56b8a (ledger l.1448 seal 682cea2eee) | = pin | b75d982e2d3908ab59928c4a8f07aeeab9cfdfe6bce5854d7692504e09ce5ac8 |
| theory/verdict_mirror.py | f2b6b73886b6410a679bee664acd1d69622d8803e2f2bde728b4b5142e717a53 (ledger l.1446 seal 0480214231) | = pin | = original |
| theory/BAR-GAP3.md | 58ae00711f40338c18fb2d544d01360a2f0252a824cafdca893fa539e677539b (ledger l.1458 seal 02eaf74b49) | = pin | 20486622b64f59b8609bba56f376043e9b8d496d70d08a498b43065ac6924361 |
| theory/BAR-GAP3-AMEND1.md | 6e977d1f0b172469c2e4d2f51c876c58137af39a34bbb25505faf9c274840c43 (ledger l.1460 seal 914ddeb60b) | = pin | 19b13748f9d3b54edc7ea41ed19921ab626d06694c6e65e1ab3eb49a38992424 |
| theory/verdict_gap3.py | dbc78ee1030aee7edba4556cb1ee07419606c124bfa689e5fba0b7319e1d7af1 (ledger l.1458 seal 02eaf74b49) | = pin | = original |
| theory/BAR-C3FIN.md | 009eb4f06f6b8a709f11153801ca097a6df11bd9ab8b36ec79dd163928a0fa44 (ledger l.1483 seal e65ab9a2c4) | = pin | 635f9753c5f407ead30592a2f19235c46f7c602c4dc9dab7e3c551a82ba17d30 |
| theory/BAR-C3FIN-AMEND1.md | f29b9789552ee77b46100ebff009644eb4157ee0cba974661e10bdc6af9edc6f (ledger l.1485 seal 1abc8ee3cb) | = pin | = original |
| theory/gap3-proof/BAR-C3FIN-AMEND2.md | 45ab1b5294def56df5bd1d54ff6e188f9ff4f2f01782b272c92c3786f549063d (ledger l.1487 seal c19a7a1c51) | = pin | = original |
| theory/gap3-proof/BAR-C3FIN-AMEND3.md | 381eceb6ac7beb159743cc2c83199f4806633af946e164556422fddbbe48e056 (ledger l.1490 seal 51e647eaba) | = pin | = original |
| theory/verdict_c3fin.py | db440391d524ac06f182b2f2b5f4e12b355568148546f5e0c72c687dee6b7808 (ledger l.1483 seal e65ab9a2c4) | = pin | = original |
| theory/BAR-COUNT56.md | 496ac409da0340d211db1f77ddc6ca76d95af709bbce5138b8243bb9c267213e (ledger l.1508 seal eecb132a19) | = pin | b0056f52983b648d927f9e2b05ec1a035e74891fd7f6d1b06154d1842a85ad68 |
| theory/verdict_count56.py | 50ebd2d97e01de2604289f878c42fb0e6d3693b90595dbd23953c0e3edf2aeba (ledger l.1508 seal eecb132a19) | = pin | = original |
| probe/mirror/mirrorlib.py | 8ae93ca41ab2cfefccbb5572b1e0cf82fd566a59cbde926c9e7063c6c6f96588 (ledger l.1449 pin; = Sec. 9) | = pin | = original |
| probe/mirror/run_mirror.py | 0600cbb8d02a70fa7a0f6034de6c84c61c59733fd0a1e5dd503482f6c879bbe6 (ledger l.1449 pin; = Sec. 9) | = pin | 600e5b2b541604bf35bff04b88e0b141542b44a8132283209fc32ea0ffcbe12f |
| probe/mirror/m5_search.py | 514173e520706dfc924d9b1e27b476f59471fd77d263c5485a901716777f5820 (ledger l.1449 pin; = Sec. 9) | = pin | 40ea72d9f61f09cd851ea047ccca8007c491a35bd86760ec284f098b6ad9ad44 |
| probe/mirror/extras_mirror.py | - (unpinned) | 699d805ab459de7447c7a914ad1d102e39a3b30a3de26cdbdbd8acf2fbbc95a5 | 467ad11287c21a4a84062572f8620b47526994410e0f6489e94880d57909e656 |
| probe/mirror/results_mirror.json | 4fd36ccfc2b4fca913d9e96a77f818699c3fa51c65ca6d9b567d7005df27976e (ledger l.1457 settle result; = Sec. 9) | = pin | = original |
| probe/mirror/out_controls.json | - (unpinned) | e075499fd923cda600d4b2a841506c3986e312a249305ef478837699f7aa30be | 0592e433d988c53aecb6cde4c9c689c59427282cebafc2be9b11cb3e1f5f1352 |
| probe/mirror/out_extras.json | - (unpinned) | 368c07107dd72b19ff2db4af5f4a476de06aacabba934b9fa6c2030d9c21a2dc | = original |
| probe/mirror/out_m5.json | - (unpinned) | f2d022adfc95e20271551861ee9e3d9f41687cf79a9f508ce2890b971435cc46 | = original |
| probe/mirror/out_m5_a.json | - (unpinned) | db4a38a06ce33291acfe13ee9438cc42fd15a6b32dc0b14e30cee26867f14e94 | = original |
| probe/mirror/out_m5_b.json | - (unpinned) | b77db92ea95e5f4cdb6fd08f36239395fc397f88e51d08d7ac517d54e9e05202 | = original |
| probe/mirror/out_main.json | - (unpinned) | 095d63b6e079898c36abd8c0596a7944f01ddee8810763b19f4f2c00bed52a5f | = original |
| probe/mirror/ctrl_m5_seed1.json | - (unpinned) | d30bf19ea26f9d190605a67b701c4318aaf70b5c50182f09d5305ad914190e71 | = original |
| probe/mirror/controls.log | - (unpinned) | d8f4a0842458cb89703ec693f24ccf655ef082ecdb519e38390f73479a9c33e0 | = original |
| probe/mirror/ctrl_m5_seed1.log | - (unpinned) | 0a30fe5e37c676aa9dc66dbd82e593fa1ddf3731696f00f89c7acf3c54ccfd91 | = original |
| probe/mirror/m5_a.log | - (unpinned) | 09db04868ad6d2ff77328fae1c9bc207685ae4afee8fa703c4bd2cfb791e595a | = original |
| probe/mirror/m5_b.log | - (unpinned) | 45b4ec2cd24335a7dd628e3d9132bf342dbfb5a89abed981044667089b30e19c | = original |
| probe/mirror/main.log | - (unpinned) | 4b55d587bdf34ce76fc5143a317c1e85ca4965b8c7d010ce91ec7440393ede92 | = original |
| probe/mirror/REPORT-MIRROR.md | - (unpinned) | 201708597997b45ffd63bec6f103d14d7d9114bbf3923ed86a3e97838706b4f1 | 2745be6e2d2b0085a53b34f613f0b3756ffe926d4218a9061cd15c24b07b947f |
| probe/reviewerB_snap/snapcore.py | 247743bd6ab98708af7a3faf2d897174a88e9ecd3f36961cdb5a1538cb28ce40 (ledger l.1449 pin) | = pin | 94d66f254c444a2ba61778c27ab79b48e470cc3ddf8ebfc0bf95c4e600181d9d |
| probe/reviewerB_snap/p3_fast.py | 69f60424ff642583fcf412647edc6b3b516bd200d84b1dc74b7966a962d29367 (ledger l.1449 pin) | = pin | d7947e4b9353a9ddb93385355a040d00ed4043c0c0a7247ed5746c8bc949fe66 |
| probe/reviewerB_snap/p9_trace.py | c4c2d5616916a8278a051e5de230de56dae87e60013c4f9b5f8336166e3c0ddb (ledger l.1449 pin) | = pin | 70e0035f65dae24661f47e1b13a837023d59f23d729ed558c666e720ded0a885 |
| probe/reviewerB_snap/cert.py | 37586561e60526101cef3dc48d860927d2b4d5922fc900476ee1d01f4260b4d6 (ledger l.1449 pin) | = pin | 8949d533edf6653571c97a80421934417bb09ca780ca87120c2ccefdd4e71a49 |
| probe/gap3/gap3lib.py | 66f13b2fb5459e225cafc431c99b9bc8d0d9077b03b6d25c4cb187f1c862778b (ledger l.1461 pin; = Sec. 9) | = pin | c5bd1c551d221738a7c3f4f0562d2e0ec7b9b2a44c8ad3d725738a3ff58929c7 |
| probe/gap3/g1_fano.py | 236148b576efc862e46dee0fa8d1956b9e228bd965293cf2c8a5e51c1df3b902 (ledger l.1461 pin; = Sec. 9) | = pin | 46e7fab24bbab5a07c54a64dfe2f7a7c3baf82a35e0671debd5f3cf12c4cdfc6 |
| probe/gap3/g1_witness.py | 393d1582ecfde1dc05f1e4c452ff9582f6814b20145e34a7e5ed6a62900f8169 (ledger l.1461 pin; = Sec. 9) | = pin | 3024998a3fa0e75a14907547df6d0df10ea36915f98edda8cae8d56fe6185bc3 |
| probe/gap3/g2_rank.py | b68e18e94428963c6a7891cd81e8a360f935e3dc5b1de708ddcb87d2f6736dfa (ledger l.1461 pin; = Sec. 9) | = pin | 67f5b46809e6441ffb00ca3c577cb841f6984ca2ef9bb85b929088a7a03f4d29 |
| probe/gap3/g3_search.py | d16c6cc490032b36a5bff6cb51fc9ee6a1452d36f7dd16838e396d42dd0e3a2a (ledger l.1461 pin; = Sec. 9) | = pin | 38eaaa78ab3edc3259aa9546c7aace1db2099526d95b3510319f80cfc576922f |
| probe/gap3/assemble.py | 28b9ac2a74b4c53ce335fe9a7941008e9be06e7e12de19ffeef7c5bf205d49b0 (ledger l.1461 pin; = Sec. 9) | = pin | 24f8764bc163079ea9b28ae01482c15e3067981708915af79e0eeacb9257aa22 |
| probe/gap3/out_G1.json | - (unpinned) | 0976dba7c36757ebfeefb7b63c49e7db52bf3ad5126eb325921709d246cdfce3 | = original |
| probe/gap3/out_G2.json | - (unpinned) | 56caa27435075f750470afa73d323f912ab178dd03f9bdee9e57a910a6d292c7 | = original |
| probe/gap3/out_G3.json | - (unpinned) | 8d1af5ba1539fba5ac61f175b7ac36f89e356ae9976a6bb0505192e9e44bf66a | = original |
| probe/gap3/out_K1.json | - (unpinned) | 0dc6af795e9d8f244f786efe4c75213f8b32a86d60df059546f8c17d76242f4c | = original |
| probe/gap3/out_K2.json | - (unpinned) | a5a49fa514b45e15705c79f7f17f427a928277b4aa2f741d4458c7e3c0d45590 | = original |
| probe/gap3/out_K3.json | - (unpinned) | 94c493c7ca91cfae6a6e92cbc3481f4ef528f4f69b98ceecfc1bbf47440c7b1b | = original |
| probe/gap3/G1.log | - (unpinned) | d4ae7851d803b2de0689a36f501f3ccd255f1ec1626db478c5f130d1c7b25c2d | = original |
| probe/gap3/G2.log | - (unpinned) | 1eaaef8251ac2e4959f52623c9128ea42952e720ee4f5f5c92869af1bcfabfd2 | = original |
| probe/gap3/G3.log | - (unpinned) | a0c5d110cf45b1bedeaf588b1db1fbf91d4970b293e6b84fe9b0d537b9a7be37 | = original |
| probe/gap3/K1.log | - (unpinned) | 8cdb4f2349e2254b0e3ee1beaf02a7cc9b9ada839b7f775e26dd6894ed5f8ed6 | = original |
| probe/gap3/K2.log | - (unpinned) | 5a7efa6b35422bdfbb857e208758c8d810440fc957d794d661394e6a22447f7e | = original |
| probe/gap3/K3.log | - (unpinned) | 9ccd55c8f10212ba561f519d29859a4e10b0e572ff435a4826b807abcd918324 | = original |
| probe/gap3/results_gap3.json | 4216e2adb89a10141f3f7fa49844a823d4b7e5e62245fe8ee6655d33b2e16bbd (ledger l.1470 settle result; = Sec. 9) | = pin | = original |
| probe/gap3/REPORT-GAP3.md | - (unpinned) | 1c31197bbfcbecc10c33f6f66ac0ca4ff228a269dc447b27bbd1fe95b0021f53 | 876356392f5d7b0c024d5c3b36dbcfb9dea2994bce07b260157e0fa59c3cf52a |
| theory/gap3-proof/scripts/c3lib.py | 3240cc8adf09297d02abba2237f1b734c402b44d30fe8c30bc29dfe755a5e0f7 (ledger l.1486 pin; = Sec. 9) | = pin | c624552d56fb4910f7cae057eaa17a1036c3bdf2bf98ed5cd3911dbf3b3aa505 |
| theory/gap3-proof/scripts/deg_check.py | 9ef8e042fad8f9dac9810dbf7c8eca12a905235c3bc63aa3fae1ac71af26b457 (PAPER Sec. 9 (hash as shipped, not ledger-pinned)) | = pin | 802ed8d2afbb028af0f6c38cdccff3c3ef8adf11f4fd4bd309d937d5ed776972 |
| theory/gap3-proof/scripts/c3fin_A.py | 703b23769a8b53a5bf9c752b7fe4764f2e7b6e52396c0f083184d2c7c5ad0552 (ledger l.1486 pin; = Sec. 9) | = pin | b3bfb3bba283329f3c7db9315a93f8ff0820378d1fc99d929b7bf362b8ab8002 |
| theory/gap3-proof/scripts/c3fin_A2.py | efa78c1e692dd20835942b754b82b7523f5c83bc2c85038700a19c7e02b61e03 (ledger l.1491 pin; = Sec. 9) | = pin | 4f81e00b4b55fde0d64038f97f064a4a8ca05531891338654957a5fb02ad7055 |
| theory/gap3-proof/scripts/c3fin_Z.py | f2381c59bd5763cb21373fa4e79afafa10aa2025aa493fcdce9fe869d494658d (ledger l.1486 pin; = Sec. 9) | = pin | 7e5d088ffd7689788de69026d5265633c92825962d8bcc67a7f6d431609e0731 |
| theory/gap3-proof/scripts/c3fin_K1.py | c6eb1c7769caf1ec179fa3ba239265673efe065ad6fff8596f6416b7e9ebd6ab (ledger l.1486 pin) | = pin | be9c168aae3e0cf2673cd7eac511c833d3705f92d16b85d9f5b64fc7870e70a8 |
| theory/gap3-proof/scripts/c3fin_K1b.py | d3745cb0628b2c487168ce33da649d725afeeba905f2d41975e9578a83bb04f9 (ledger l.1488 pin; = Sec. 9) | = pin | 8b1e6da7576465030df938172a11b3264232f8ddee8c93e379a3d86114960c84 |
| theory/gap3-proof/scripts/c3fin_count.py | 08752dd26dccacc5170e05e8bea2a68e0c49075ed61f7bd66d9bc35918a8883d (ledger l.1484 pin; = Sec. 9) | = pin | 6d401936761256eabbd2de5b4cb7d18d8703231a926002529517358dab9401d8 |
| theory/gap3-proof/scripts/c3fin_assemble.py | 003f8fa637a1d655da43c9bcb1ffce6c70be4c93bf55ae32ce0c938c3981dc5a (ledger l.1492 pin; = Sec. 9) | = pin | 1086d7fb6f323cff60a563abcab87dc26b6a4a60d756498648d4bde6d60fd046 |
| theory/gap3-proof/scripts/run_c3fin_A_main.sh | 852dd1b30ed837aada7cf1d876dd6b198febec6198667028231f3c9b75f3c7ed (ledger l.1491 pin; = Sec. 9) | = pin | b41782baeb8b2002e4e56ab7b9c087cda104ab54281891c5a44a7505fc63fbe4 |
| theory/gap3-proof/results_c3fin.json | 29308540046d42a43a4d9d5f0d886e7e5d9852fe2f3c0557404355c05e846703 (ledger l.1500 settle result; = Sec. 9) | = pin | = original |
| theory/gap3-proof/out_deg.json | - (unpinned) | 23a78e7ce5732f7be967c4b0388c5d410b826ce7c8886ac345a1aa787ee05a4e | = original |
| theory/gap3-proof/out_c3fin_N1.json | - (unpinned) | ed5b3b0490c770bd6112272ff3a491fd2f5e5f49a4a03aef63d6444fb4f9d8f9 | = original |
| theory/gap3-proof/out_c3fin_P2.json | - (unpinned) | b052fc765bddf0150c06bf2d0991b1ee106400df53833175e7519258ddcda8b9 | = original |
| theory/gap3-proof/deg_check.log | - (unpinned) | ca06928d370305de7676959f81d8beab6027b9e6d8a058e566a0570a1b8550e5 | = original |
| theory/gap3-proof/c3fin_A_main.log | - (unpinned) | 7eb2c9423e6872865746a6938ad04080580556bde1e02a81cb24f0c5fe509532 | 25f4146480ae727437a1e639f89e8eb2f1bf911b761e381ba3d29e0200dbf1eb |
| theory/gap3-proof/c3fin_K1B.log | - (unpinned) | 522bd44e885e56e3d12ae394fae66d8d075d398f4cdc1b1a3d3eb8de55fef2cc | = original |
| theory/gap3-proof/c3fin_K1B_p2.log | - (unpinned) | 0a1ce25904b83a82b75db8bbdb7d1aa5a2f80c19e0397d0b14a3f7a1103185f4 | = original |
| theory/gap3-proof/c3fin_N1.log | - (unpinned) | 194b13bf97b6f583f20a67d62229c66e67314baf7583cf8a5006a1cd6fb16bd3 | = original |
| theory/gap3-proof/c3fin_P2.log | - (unpinned) | ad3dde4662be68ef26844b8f99245c890f68af52aff9cad9b67edf968c8d82de | = original |
| theory/gap3-proof/c3fin_Z_cross.log | - (unpinned) | c88c28418c7b218f3ec73b6f8c7d53468310900b2439a301bdea04f879d9dd15 | = original |
| theory/gap3-proof/c3fin_Z_main.log | - (unpinned) | 2f77af12fcede1f5f5c2164fd19aad0493771ee54e923f8f46bd24e96b4a785e | = original |
| theory/gap3-proof/c3fin_assemble.log | - (unpinned) | 07ebb313e38dd98a692e2053c8326fc30b5dd57379dd4813790aa4d799abda74 | = original |
| theory/gap3-proof/sing/c3finA2_A_6001_0_0_0_28.prog | - (unpinned) | 8cd886bc2a705b473b3b19c300f732ad988dc9a167d10e6fb9af4e5591690f34 | = original |
| theory/gap3-proof/sing/c3finA2_A_6001_1_0_0_28.prog | - (unpinned) | e1a0042766d6bb32b53e11910952a9955ce3ccade0959f896294decb69384558 | = original |
| theory/gap3-proof/sing/c3finA2_A_6001_2_0_0_28.prog | - (unpinned) | c1a544261de1b34f25175532baf47c979bb9f8f372deacd44b8452f01de207ec | = original |
| theory/gap3-proof/sing/c3finA2_Ar_6001_0_0_0_28.prog | - (unpinned) | 24679185c2362cf9697f3bb60ab07c19c3300dc1241e811a116865c00e1606f1 | = original |
| theory/gap3-proof/sing/c3finA2_Ar_6001_1_0_0_28.prog | - (unpinned) | 5cc49b96e175362cc8209492604a31bb426e141190a6debd5a8d455525f38c18 | = original |
| theory/gap3-proof/sing/c3finA2_Ar_6001_2_0_0_28.prog | - (unpinned) | 74fc4f755c722cea09d7c3956eec4e3240d8cc56d0c4333aca771c566fafc659 | = original |
| theory/gap3-proof/sing/c3finZ_W_6001_0_0.prog | - (unpinned) | 6e1dac489662921f3fc9c6044738242773b310057bda34c5a23108d41e758608 | = original |
| theory/gap3-proof/sing/c3finZ_W_6001_0_0.sing | - (unpinned) | b105ea62b9561fa21e6c1e0f7e418c6bc20c84bcaddafb98844fd35f70f922f5 | 16d723ecc1a6d4cbb861074c5307c464960044719d315e6825172a0a60b8dcb0 |
| theory/gap3-proof/sing/c3finZ_W_6001_0_1.prog | - (unpinned) | 6e1dac489662921f3fc9c6044738242773b310057bda34c5a23108d41e758608 | = original |
| theory/gap3-proof/sing/c3finZ_W_6001_0_1.sing | - (unpinned) | fa037eb42c449aeaaa67b97a62a45cd828164cf10fc5239d67b726e38eb4f7a9 | 58f90d39f1d1cf66d8fa46361a0b64ef8544ba37bf2a65698b53668343553478 |
| theory/gap3-proof/sing/c3finZ_W_6001_1_0.prog | - (unpinned) | 6e1dac489662921f3fc9c6044738242773b310057bda34c5a23108d41e758608 | = original |
| theory/gap3-proof/sing/c3finZ_W_6001_1_0.sing | - (unpinned) | ea5d718ea1278b45e86f98932376c6e8748b0a848ab81749ccd57027cdc090fc | 6d599705ded90a0f6555cd33fb2295dd7dceda496552b676fda524cb63c9ae5e |
| theory/gap3-proof/sing/c3finZ_W_6001_1_1.prog | - (unpinned) | a6cdf14cba9500f86cf81106687bd99f34f1bdf70ec51ad3e4c8aae66fa0689d | = original |
| theory/gap3-proof/sing/c3finZ_W_6001_1_1.sing | - (unpinned) | aa6320c9ba574aae087cf4c5ee235078005bfcb259acece31b8407b1de94e0f3 | 0fe28183bd0a1e93ae469f1e3a7c106ed97078f22819e28800ce911a5679f850 |
| theory/gap3-proof/sing/c3finZ_W_6001_2_0.prog | - (unpinned) | a6cdf14cba9500f86cf81106687bd99f34f1bdf70ec51ad3e4c8aae66fa0689d | = original |
| theory/gap3-proof/sing/c3finZ_W_6001_2_0.sing | - (unpinned) | da96ad32efac635c8b9fbc983d818e42affa7d53465df0ddf42d22720a5ac9be | 7a60448b4fef9502b848a838cd564e45ec724e817bc23d30c4b1e41731b4e6b8 |
| theory/gap3-proof/sing/c3finZ_W_6001_2_1.prog | - (unpinned) | 6e1dac489662921f3fc9c6044738242773b310057bda34c5a23108d41e758608 | = original |
| theory/gap3-proof/sing/c3finZ_W_6001_2_1.sing | - (unpinned) | 86afdbaa54ee11e20071a2800d0ff4652544db505268c21c8bb5fd2ae09f94e4 | 1d2c819a51c9315c3ea2b38e46ef32efd23a61e587de207eb42f4ebe0f7278b1 |
| theory/gap3-proof/sing/c3finZ_Winv_6001_0_0.prog | - (unpinned) | a6cdf14cba9500f86cf81106687bd99f34f1bdf70ec51ad3e4c8aae66fa0689d | = original |
| theory/gap3-proof/sing/c3finZ_Winv_6001_0_0.sing | - (unpinned) | 7fba4944c97deef43d027324a3dd09ca72eb3f76c7d8d7119b774538634c938d | 57deb0a5a3635ec479bd8ffd173363dc84b3a2062d5ca4b5175be6f8906a0296 |
| theory/gap3-proof/sing/c3finZ_Winv_6001_1_0.prog | - (unpinned) | 6e1dac489662921f3fc9c6044738242773b310057bda34c5a23108d41e758608 | = original |
| theory/gap3-proof/sing/c3finZ_Winv_6001_1_0.sing | - (unpinned) | 26f9126746e3e910bdd1da88bce97a0f1aa387ecaed88e16cb4f13b93e5154e2 | b679e664533ebf3e08934a889ec74c1cfc28ce963d6ae5277621197811e568c7 |
| theory/gap3-proof/sing/c3finZ_Winv_6001_2_0.prog | - (unpinned) | 6e1dac489662921f3fc9c6044738242773b310057bda34c5a23108d41e758608 | = original |
| theory/gap3-proof/sing/c3finZ_Winv_6001_2_0.sing | - (unpinned) | 7a131537a3bcdeb269960d3b32a45d46121eb444b3bbc7f5b444ea09acea0a68 | 5eb55d4b552678829e7d5421ac4ee3ce6edc55ccf4920bac910f15ad0c7c366f |
| theory/gap3-proof/sing/c3finA2K1K1A2_A_4242_0_0_0_1.prog | - (unpinned) | c149d079bb87b95aa21b34ecaee6bd673eb148c3869bc89167985f974f73d29c | = original |
| theory/gap3-proof/sing/c3finA2K1K1A2_A_4242_0_0_0_1_c0_1.prog | - (unpinned) | afa5c55477774f8ab945edfa4b552224d1e5836d7781ad300da4e64b53e57827 | = original |
| theory/gap3-proof/sing/c3finA2K1K1A2_A_4242_0_0_0_1_c0_1_base.prog | - (unpinned) | ea9a6da81ab43db872c5c84d2325779fe2abb9806a1efb9c9add09150455bf58 | = original |
| theory/gap3-proof/sing/c3finA2K1K1A2_A_4242_0_1_0_1.prog | - (unpinned) | ba319fcd09ff19b30b5b89ee5a3f238181141912942fa088476d30039144f9b8 | = original |
| theory/gap3-proof/sing/c3finA2K1K1A2_A_4242_0_1_0_1_c0_1.prog | - (unpinned) | 2b1eca6a7330a0e40746865123b5995ca04cd5bbd11e0216c75e116f4c668b34 | = original |
| theory/gap3-proof/sing/c3finA2K1K1A2_A_4242_0_1_0_1_c0_1_base.prog | - (unpinned) | 9b442fe56ff6dfee449684c82fb23643e38698ab9ff52a097edb39c3e3f18243 | = original |
| theory/gap3-proof/sing/c3finZK1_W_4242_0_0.prog | - (unpinned) | 70697fc2cf6d2895b185c68a0a509ba0cd6bede95064e6f3a16cadc6c13fe634 | = original |
| theory/gap3-proof/sing/c3finZK1_W_4242_0_0.sing | - (unpinned) | 23590b72ddc8210883c73e03ae9d47d40b264f5fe9a4992cad8a18dbc6032ad1 | bcb154e0ae989ffb38a291a4873d752fb6204eb0da1251232669389b596451db |
| theory/gap3-proof/sing/c3finZK1_W_4242_0_1.prog | - (unpinned) | 70697fc2cf6d2895b185c68a0a509ba0cd6bede95064e6f3a16cadc6c13fe634 | = original |
| theory/gap3-proof/sing/c3finZK1_W_4242_0_1.sing | - (unpinned) | 416ff199f34d35e462fd30dc6d15d00d0866b6d4e33e3a7e53ff701a6d3963f0 | 9f6b007bea0e3ab88347a8f5d8f11a31cb665ae7ffdea9635a2191927f1e3054 |
| theory/gap3-proof/sing/K1A.json | - (unpinned) | 20e45b464eed7abd7413d0dfb611ca6802a47998e219e52b53a32ec1d600e185 | = original |
| theory/gap3-proof/sing/K1A2.json | - (unpinned) | e11cebbd2a6211bf9520571aed5e3902782d7ee4c1c2b41fed67b08c5136dfc8 | = original |
| theory/gap3-proof/sing/K1B.json | - (unpinned) | 49889c3ee92da92b50920f3b85a1da94039ff01cf54c5665ac39b9da7524c4a8 | = original |
| theory/gap3-proof/sing/W_6001_1073741833.json | - (unpinned) | 7600edbffa0f2464c2beaa2dd459b97693e44ce16950c0159e5cd0f278dd7439 | = original |
| theory/gap3-proof/sing/W_6001_1073741857.json | - (unpinned) | 23048cb15d633bf241eff3836ca4a40d34b8c1ec53b45a85ef3a36d7de04efd8 | = original |
| theory/gap3-proof/referee/count2d.py | bb3468b3682757b37a91e6627a600c68a0fb4b05624c1256efd1ee740ed9b338 (PAPER Sec. 9 (hash as shipped, not ledger-pinned)) | = pin | = original |
| theory/gap3-proof/referee/ctrl_product.log | - (unpinned) | 0d1b034f2f34de13c44da42bf4846d5713a99d6af92d3883378ed38f63f5a102 | = original |
| theory/gap3-proof/referee/ctrl_product.py | 43c11eea892e7f3e50f711a54b9f274497e7aef9d695a79e20cbd29743a443c2 (PAPER Sec. 9 (hash as shipped, not ledger-pinned)) | = pin | 38d203d1c7685a11c89bf82294eeeea9e20e9d9d1ab4691c7ab4f92baf8ea81a |
| theory/gap3-proof/referee/deg_ref_product.sing | - (unpinned) | 9a44315e5f0efbc37e29a5f012f1e064d0e4af3a50ca41f5cdbdc249dcf21139 | = original |
| theory/gap3-proof/referee/deg_ref_random.sing | - (unpinned) | 9fbce0ee3122e81932e8ba8585088cbdbac0fb63afafb4859c90631f1a245aa5 | = original |
| theory/gap3-proof/referee2/A_6001_c0_01.log | - (unpinned) | 9e2696cea638242d7f54b1bcb606f0aa6f8bb692b0cc2b9b363d4e9841f0e0e9 | = original |
| theory/gap3-proof/referee2/A_6001_c0_01.out | - (unpinned) | 4f3f146977fa0fbf6db931cb87c02b7f248216e915cb4aeae62660b509577ddb | = original |
| theory/gap3-proof/referee2/A_6001_c0_01.sing | - (unpinned) | 8a18b7408e8335da4b94fb72cba49ff6bf1997194d7476b25d7fd5db89490268 | c2b375b12d112d17fc6c6780ab56fd58c957d6a49f5ff7d924cab1bd4b08f7d3 |
| theory/gap3-proof/referee2/K1A2_c0_01.log | - (unpinned) | 748c5e5509aacc5c0311278545f91063596374d9a26e307385f124fab3753f50 | d7763865cd8a7b160f9d002b0d0aac62ad078699a5dbcff928db0e1dcd375449 |
| theory/gap3-proof/referee2/K1A2_c0_01.out | - (unpinned) | 99019c4d7e94f0db7ba2f9d528175d0406a4c743df425de14ab091b90c6ac330 | = original |
| theory/gap3-proof/referee2/K1A2_c0_01.sing | - (unpinned) | d19b69436b6f096df4379b445c9c10ac0714cb1ccf4fb57e9f93fd1558a61a0e | c50a0e01c5a76df4554e17d6119318cc6c6c8e791319b7b214e00d8b175b0b95 |
| theory/gap3-proof/referee2/K1A2_c0_01_rad.log | - (unpinned) | 2c9dd36c0aa10506e445ed51c3fa01798ec0d627ebe078abfa995beee1f94166 | 0f5726f0c772ee3c3243d81c0c981d1c7549569e59405e25518ff60657994088 |
| theory/gap3-proof/referee2/K1A2_c0_01_rad.out | - (unpinned) | cc19ad64634e0f55eba406b48752c6ca3b45b9594082fdb324255a3ec390a1e2 | = original |
| theory/gap3-proof/referee2/K1A2_c0_01_rad.sing | - (unpinned) | b2e76c22556a11001e12827a3b3d3cbd9927aab5421b14a0943495e767bb85c9 | f72789938252a3dcb748754aa89d9238c9b911c22e39700cf7089b1e6dec496c |
| theory/gap3-proof/referee2/K1A2_c0_01_rad2.sing | - (unpinned) | 223175cbc59e7307e221e8d58f04d898c19a144594819f6b6260433570d93feb | 98e4bbd0986c785bb49a4c43e62de932ba0b5c350c342d148c0126dae895c3af |
| theory/gap3-proof/referee2/r2_chartA.py | 8610f2d42cf010e5e4626373f5d29c4290f61cdbd16bf5dc7e6d0b0600b32054 (PAPER Sec. 9 (hash as shipped, not ledger-pinned)) | = pin | 84bd51113d2a2e9863999c0dfc0360bed451fd66b49c82457550b5a629b7779f |
| theory/gap3-proof/referee2/r2_reduced.py | ff97a61353e49a4c18a375b407e843c56bff4c8126966e9b447ce3108dac814d (PAPER Sec. 9 (hash as shipped, not ledger-pinned)) | = pin | 973ccf3bb8abf4c5ceb1e3b1b739083d0492a81acf55ebd7c501df2fb18c66ec |
| theory/gap3-proof/referee2/reduced_6001_c0_T.log | - (unpinned) | 041ac68ab7e307e9b8fc1c3b681a50395b273600ff134cae84fb85c39564a550 | = original |
| theory/gap3-proof/posthoc_shared_a/out_shared_a_N1.json | - (unpinned) | 0789c5220583b960b014950e505516b2664488386df600cf371f535446545aac | = original |
| theory/gap3-proof/posthoc_shared_a/out_shared_a_P2.json | - (unpinned) | bd7415c1dfb469c97d8853463218174c7d6c3d564d73d9a36ea76ab797b018c4 | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x2x2_6001_0_0.sing | - (unpinned) | e307b6d91e888f12c7f34fb6deab6001a295385c9c1073b2950b98a8e038def9 | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x2x2_6002_0_0.sing | - (unpinned) | 7b6577b5127fa7b4bc0c87507d6a87268342d8e234bf1edf56d548fe56c9c133 | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x2x2_6003_0_0.sing | - (unpinned) | 93318b41739a5bc73d67c5c8152b727ea3961ab1789941eba2d9f88b820b20ec | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x2x2_6004_0_0.sing | - (unpinned) | 8426a6bd04d0fab5f90472b54333c2922b77ec0e971027948a88547b1aee6493 | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x2x2_6005_0_0.sing | - (unpinned) | 32fee3820b819fbe4c6b48f0e42c29be9531a470b1b0b365f5023a4d0beafb5f | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6101_0_0.sing | - (unpinned) | 897c40198a041fb39ca6a3596012cda0f46a9a05809b5d43aabe96e91c20e27d | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6101_0_1.sing | - (unpinned) | 8d588a06f67969d5909e104d3fe61c825536597d778a3a97fbb4d81103e72f01 | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6102_0_0.sing | - (unpinned) | 01aa1f6c084eeeb1bfe3f27fd03ed0b26feecf9653041fbcfc7f726f0797691f | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6102_0_1.sing | - (unpinned) | 814c91c199e244c8f75b0e448c3fd417a28907ab572fa7c904f66eb1521543e4 | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6103_0_0.sing | - (unpinned) | d4902c26133bed4ac69aa997f7536672ab5b1ebe36676d4d8b9925e67fb09dde | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6103_0_1.sing | - (unpinned) | cbe897ea4e52fd13a46feb83374a6d10028fdfb37a67af73cc81acbc8a472934 | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6104_0_0.sing | - (unpinned) | 94e8422d6570ba80e2f4b182e8a05643f685977e5d64351269eadbace47c1206 | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6104_0_1.sing | - (unpinned) | 26b3a7866a803644156997ee99002d6c806bc874d23f526f572b84f7cb50098e | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6105_0_0.sing | - (unpinned) | 6087ff94183f6fdc7749ddce25f4b87c5da615be9e5a52b00432ff486ebb39d0 | = original |
| theory/gap3-proof/posthoc_shared_a/sha_2x3_6105_0_1.sing | - (unpinned) | 2e489e9555a1e6e66bad38653d8e7b9f3f31c8d8146fe8231451d8b66ff0fa95 | = original |
| theory/gap3-proof/posthoc_shared_a/shared_a.py | 2319878fc3c30ecd782a1370e9f273df0e5d19df2904d02d0eea8d3f99191430 (PAPER Sec. 9 (hash as shipped, not ledger-pinned)) | = pin | fc32a6278d3a577dd532a02a806cee84d1c3f56c2a301f71c9424988e1aa0489 |
| theory/gap3-proof/posthoc_shared_a/shared_a_N1.log | - (unpinned) | e8354efb3fd891cb1ae0736ff8ca0df8a417d749f0520986890f4289e5b1605b | = original |
| theory/gap3-proof/posthoc_shared_a/shared_a_P2.log | - (unpinned) | d672fa96511cb42199ab53041888eaa0eccc57f6df10c1ff642ed9d8dce65bd7 | = original |
| theory/gap3-proof/posthoc_shared_a/test.json | - (unpinned) | e2c280cf8d64fbf33955b7ba93871e67809da05a87804db4191820e6f100e994 | = original |
| theory/gap3-proof/posthoc_W6001/check_W6001.log | - (unpinned) | 853e6198ed46352618a4231976c1abc323c57499376576a5d2e5582e9b529f5e | d95fa8eae031c6cfcf160218f7f256e45de3fa2dfc94cc27af7102a21f5f4d90 |
| theory/gap3-proof/posthoc_W6001/check_W6001.py | d6376b90770fde45e476aa20b88ee5611b081cb46ef119f53af4fd8181f68b78 (PAPER Sec. 9 (hash as shipped, not ledger-pinned)) | = pin | 53a1f99e3298d200bdc2e1d43582ad33d4daab88cec049165d876207df0950e6 |
| theory/gap3-proof/posthoc_W6001/out_W6001.json | - (unpinned) | fc5f67ab82662ab169181ef26993e7c4b6682459a15d7ded667f7f39f76a7160 | 4ac25be1cffdc8e2ad6d27c30c8a2c3661965a3a51bc6ab71dca9759233acc6f |
| theory/gap3-proof/count56/PINS.md | - (unpinned) | c3958371e5b9540d40094cdecd06ffc5febe443dcdd1020227263c4250c48f2f | = original |
| theory/gap3-proof/count56/count56_sing.py | 73ce3087cd25d86068a029eeb004d244c48703384224f7aa6b4ee026e5b18927 (PAPER Sec. 9 (pre-run record count56/PINS.md)) | = pin | 517a0967397fe786da274bfdd85d592e7a263bfd9dfb4812f5aab4bb59218ea8 |
| theory/gap3-proof/count56/results_count56.json | 962134702d854decb47aa3066b01529acc2b22c59a73e086d934c36e851fd309 (ledger l.1509 settle result; = Sec. 9) | = pin | = original |
| theory/gap3-proof/count56/verdict_count56.out | - (unpinned) | 1bce2098a112478832281e15ab356c6b901c8b17e75386062873deb4ac21389b | = original |
| theory/gap3-proof/count56/sing_d3_s1_p32003.sing | - (unpinned) | 68f3311bd40f98d1a96924cb4d01cd3d7a6bd686464740cff08cba6688e7efe0 | = original |
| theory/gap3-proof/count56/sing_d3_s1_p32003_squared.sing | - (unpinned) | 6f4b8dd76a021d3a742987285a34f1421e0c8f0d144238b14e15c4ca223bce44 | = original |
| theory/gap3-proof/count56/sing_d3_s2_p32003.sing | - (unpinned) | c351cb41a0833fb77266bc6ce1e2802e6d4a796957a5e0f219705fea7f27db02 | = original |
| theory/gap3-proof/count56/sing_d3_s7_p32003.sing | - (unpinned) | 486d7b2e67cb2986c6d919879011c93ece49b027a303e46a7164b2d7930f9910 | = original |
| theory/gap3-proof/count56/sing_d4_s1_p32003.sing | - (unpinned) | 088d7b72ff62c83d528a1973eeeb65f1b7ef3f3ad0aecfa2c77fd9f7641ae25e | = original |
| theory/gap3-proof/count56/sing_d4_s1_p32003_squared.sing | - (unpinned) | 6ea1ca57e2196127efc6f384c984e246c903732ed60f0129d332074543a6e4b2 | = original |
| theory/gap3-proof/count56/sing_d4_s2_p32003.sing | - (unpinned) | 898241729836cd460f6928868131b1ff93428a0dbadf504f80d07cf01461428c | = original |
| theory/gap3-proof/count56/sing_d4_s8_p32003.sing | - (unpinned) | 9c0c46522a24b1967913a774e7c3fd8c46b68eda08967f0583076fa7f2da9732 | = original |
| theory/gap3-proof/count56/sing_d4_s9_p32003_planted.sing | - (unpinned) | 28b6648253f12617a527e5d91dced97f25165773d392ca388a85d47dc2ad00fa | = original |
| theory/gap3-proof/count56/sing_d5_s2_p32003.sing | - (unpinned) | fcd0a2f5ae21e328e03ccb5878dfbdbe26b98e63fd4705f3ce331594c2f97a1e | = original |
| theory/gap3-proof/count56/sing_d5_s3_p32003.sing | - (unpinned) | c18922f40817dd28901cdbd80695abdb90efd106e62c857c1ac82cfb8dd04253 | = original |
| theory/gap3-proof/count56/sing_d5_s4_p32003.sing | - (unpinned) | 65f024329a0d380a75b464bc5deb4b2039df9633414e58b5e6857a326c011ab6 | = original |
| theory/gap3-proof/count56/sing_d6_s1_p32003.sing | - (unpinned) | 1cded971bdce86a509930d9f7794bd2dd32cd59f4565d05736e3cfdf6c1cfaa7 | = original |
| theory/gap3-proof/count56/sing_d6_s2_p32003.sing | - (unpinned) | 292fd4e8e1c6cb4fbbdecb0b9c4c7b61f57181a28ab5b8649a931d6df0f998bc | = original |
| theory/gap3-proof/count56/sing_d6_s3_p32003.sing | - (unpinned) | 34159a9c007f52bed33553570df8db742f0721092b8df15fe79a0a33eeb16f42 | = original |
| theory/gap3-proof/count56/main_run.log | - (unpinned) | e957800f987efbb85c0aa175057a044e933a76631b17a4d108af23018e85a19b | = original |

## Release documents

- PAPER.md: `4f68db0f79a3109291436cd6e36aac4fc1ad5c633cdf4e1f71fca28ec0589108`
- README.md: `ae8324b186f077b45de3151179e827bb388c42a97cf3c2e9b5467050752b1c9f`
- brand/doi.svg, brand/licence.svg, brand/lab.svg (badges): see MANIFEST.sha256
- paper.pdf (typeset from PAPER.md by tools/make_pdf.py): `40d808557fa9adcc8bb901545f2d3302b9468535ccd3d8731537bec6115bb623`
- LEDGER-EXCERPT.md: `558e3c6959154ac604f793d4020af59313195bb2ea647825f4ae97303c853919`
