import json

from legal_verify.preflight import EXPECTED_MODEL, check_env, estimate, usd_balance

GOOD_ENV = {"LLM_MODEL": EXPECTED_MODEL, "LLM_BASE_URL": "https://generativelanguage.googleapis.com/v1beta/openai/",
            "LLM_API_KEY": "paid", "LLM_API_KEY1": "free1", "LLM_API_KEY2": "free2", "JUDGE_API_KEY": "j"}


def test_check_env_passes_for_paid_key_on_gemini():
    assert check_env(GOOD_ENV) == []


def test_check_env_rejects_free_backup_key_other_model_and_endpoint():
    env = {**GOOD_ENV, "LLM_API_KEY": "free2", "LLM_MODEL": "gemini-other", "LLM_BASE_URL": "https://openrouter.ai/api/v1"}
    errors = check_env(env)
    assert len(errors) == 3
    assert any("free tier" in e for e in errors)


def test_check_env_reports_missing_keys():
    env = {k: v for k, v in GOOD_ENV.items() if k not in ("LLM_API_KEY", "JUDGE_API_KEY")}
    assert check_env(env) == ["thiếu LLM_API_KEY", "thiếu JUDGE_API_KEY"]


def test_estimate_scales_dev_means_and_lists_missing(tmp_path):
    for config, mean in (("b0", 1.0), ("b4", 13.0)):
        (tmp_path / config).mkdir()
        (tmp_path / config / "summary.json").write_text(json.dumps({"mean_llm_requests": mean}))
    est = estimate(tmp_path, n_locked=10, configs=["b0", "b4", "b2"])
    assert est["gemini_requests"] == 140
    assert est["judge_calls"] == 45
    assert est["missing"] == ["b2"]
    assert est["judge_usd"][0] < est["judge_usd"][1]


def test_usd_balance_picks_usd_entry():
    payload = {"is_available": True, "balance_infos": [{"currency": "CNY", "total_balance": "70.00"},
                                                        {"currency": "USD", "total_balance": "10.93"}]}
    assert usd_balance(payload) == 10.93
    assert usd_balance({"balance_infos": [{"currency": "CNY", "total_balance": "1"}]}) is None
