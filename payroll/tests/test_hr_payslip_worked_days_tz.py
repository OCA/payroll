# Copyright 2026 INVITU (<https://www.invitu.com>)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from datetime import date

from .common import TestPayslipBase


class TestWorkedDaysTz(TestPayslipBase):
    def setUp(self):
        super().setUp()
        self.calendar_tahiti = self.ResourceCalendar.create(
            {"name": "Mon-Fri Tahiti", "tz": "Pacific/Tahiti"}
        )
        self.calendar_tahiti.attendance_ids.unlink()
        for day in ["0", "1", "2", "3", "4"]:
            for name, period, hour_from, hour_to in (
                ("Morning", "morning", 8, 12),
                ("Afternoon", "afternoon", 13, 17),
            ):
                self.CalendarAttendance.create(
                    {
                        "calendar_id": self.calendar_tahiti.id,
                        "dayofweek": day,
                        "name": name,
                        "day_period": period,
                        "hour_from": hour_from,
                        "hour_to": hour_to,
                    }
                )
        self.richard_emp.write(
            {"resource_calendar_id": self.calendar_tahiti.id, "tz": "Pacific/Tahiti"}
        )
        self.richard_contract.write(
            {
                "date_start": date(2026, 1, 1),
                "resource_calendar_id": self.calendar_tahiti.id,
            }
        )

    def test_worked_days_calendar_tz(self):
        """November 2026: 21 working days of 8 hours in Pacific/Tahiti."""
        lines = self.Payslip.get_worked_day_lines(
            self.richard_contract, date(2026, 11, 1), date(2026, 11, 30)
        )
        work100 = next(line for line in lines if line["code"] == "WORK100")
        self.assertEqual(work100["number_of_hours"], 168.0)
        self.assertEqual(work100["number_of_days"], 21.0)

    def test_leave_last_day_tz(self):
        """A full-day leave on the last working day of the month."""
        leave_type = self.env["hr.leave.type"].create(
            {
                "name": "Unpaid",
                "requires_allocation": "no",
                "leave_validation_type": "no_validation",
            }
        )
        self.env["hr.leave"].create(
            {
                "name": "Leave",
                "employee_id": self.richard_emp.id,
                "holiday_status_id": leave_type.id,
                "request_date_from": date(2026, 11, 30),
                "request_date_to": date(2026, 11, 30),
            }
        )
        lines = self.Payslip.get_worked_day_lines(
            self.richard_contract, date(2026, 11, 1), date(2026, 11, 30)
        )
        leave = next(line for line in lines if line["code"] == "GLOBAL")
        self.assertEqual(abs(leave["number_of_hours"]), 8.0)
        self.assertEqual(abs(leave["number_of_days"]), 1.0)
