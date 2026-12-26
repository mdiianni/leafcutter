"""Tests for gen7+ instance families and Savings Plan generation eligibility."""
import analyse_ec2


def test_instance_generation_parsing():
    assert analyse_ec2.instance_generation("m7i.large") == 7
    assert analyse_ec2.instance_generation("m7i-flex.large") == 7
    assert analyse_ec2.instance_generation("c8g.xlarge") == 8
    assert analyse_ec2.instance_generation("t3a.small") == 3


def test_sp_eligibility_cutoff():
    assert not analyse_ec2.sp_eligible("m6i.large")
    assert not analyse_ec2.sp_eligible("m5.large")
    assert analyse_ec2.sp_eligible("m7a.large")
    assert analyse_ec2.sp_eligible("r8g.large")


def test_family_upgrade_targets_are_sp_eligible():
    for fam, tgt in analyse_ec2.NEWER_FAMILY_MAP.items():
        assert analyse_ec2.instance_generation(tgt) >= analyse_ec2.SP_MIN_GENERATION, fam


def test_gen8_upgrade_and_pricing():
    assert analyse_ec2.newer_x86_type("m7i.large") == "m8i.large"
    assert analyse_ec2.graviton_type("c8i.xlarge") == "c8g.xlarge"
    assert analyse_ec2.od_price("r8a.2xlarge")
