from hr_to_payroll_sync import main


def test_main(capsys):
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello from hr-to-payroll-sync!\n"
