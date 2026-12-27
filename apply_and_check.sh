#!/usr/bin/env bash
set -euo pipefail
echo "=== Running tools/gemini_seo_step345.py ==="
python3 tools/gemini_seo_step345.py
echo "=== Running tools/gemini_seo_step67.py ==="
python3 tools/gemini_seo_step67.py
echo "=== Running tools/gemini_seo_step8_10.py ==="
python3 tools/gemini_seo_step8_10.py
echo "=== Running tools/gemini_seo_step9.py ==="
python3 tools/gemini_seo_step9.py
echo "=== Running tools/gemini_seo_step11_meo.py ==="
python3 tools/gemini_seo_step11_meo.py
echo "=== Running tools/gemini_seo_step12.py ==="
python3 tools/gemini_seo_step12.py
echo "=== Running tools/gemini_seo_step12_aio.py ==="
python3 tools/gemini_seo_step12_aio.py
echo "=== Running tools/gemini_seo_step13_kyotsu_niji.py ==="
python3 tools/gemini_seo_step13_kyotsu_niji.py
echo "=== Running tools/gemini_seo_step14_univ_subjects.py ==="
python3 tools/gemini_seo_step14_univ_subjects.py
echo "=== Running tools/gemini_seo_step15_march_kankandoritsu.py ==="
python3 tools/gemini_seo_step15_march_kankandoritsu.py
echo "=== Running tools/gemini_seo_step16_regional_national.py ==="
python3 tools/gemini_seo_step16_regional_national.py
echo "=== Running tools/gemini_seo_step17_private_history_sophia.py ==="
python3 tools/gemini_seo_step17_private_history_sophia.py
echo "=== Running tools/gemini_seo_step18_chugaku_koko_suisen_support.py ==="
python3 tools/gemini_seo_step18_chugaku_koko_suisen_support.py
echo "=== Running tools/gemini_seo_step19_footer_fix_and_clusters.py ==="
python3 tools/gemini_seo_step19_footer_fix_and_clusters.py
echo "=== Running tools/gemini_seo_step20_study_guides_and_remaining_specialty.py ==="
python3 tools/gemini_seo_step20_study_guides_and_remaining_specialty.py
echo "=== Running tools/gemini_seo_step21_terms_data_and_remaining_clusters.py ==="
python3 tools/gemini_seo_step21_terms_data_and_remaining_clusters.py
echo "=== Running tools/gemini_seo_step22_futoko_manabinaoshi_nationwide_univs.py ==="
python3 tools/gemini_seo_step22_futoko_manabinaoshi_nationwide_univs.py
echo "=== Running tools/gemini_seo_step23_homepage_cwv_and_12_public_national_univs.py ==="
python3 tools/gemini_seo_step23_homepage_cwv_and_12_public_national_univs.py
echo "=== Running tools/gemini_seo_step24_kyotsu_all19_and_niji_title_overhaul.py ==="
python3 tools/gemini_seo_step24_kyotsu_all19_and_niji_title_overhaul.py
echo "=== Running tools/gemini_seo_step25_zeroyen_pillars.py ==="
python3 tools/gemini_seo_step25_zeroyen_pillars.py
echo "=== Running tools/gemini_seo_step26_19subjects_spec_and_nijishiken_top10.py ==="
python3 tools/gemini_seo_step26_19subjects_spec_and_nijishiken_top10.py
echo "=== Running tools/gemini_seo_step27_top_faculties_2027_upgrade.py ==="
python3 tools/gemini_seo_step27_top_faculties_2027_upgrade.py
echo "=== GA4 & SEO Build Check ==="
python3 tools/ga4_r28.py
TZ=Asia/Tokyo python3 build.py --check
echo "ALL DONE (Step 1-27)"
