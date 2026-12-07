"""Bounded regression checks; run with unittest, no tenant or Excel dependency."""
from copy import deepcopy
from fractions import Fraction
import unittest
from unittest.mock import patch

from practice.checks.check_rows import (lesson13, lesson14, lesson15, lesson16, lesson17,
                                      m3_rows, m3_metrics, checked_rate, relative_change,
                                      lesson14_targets, resource, block)


class LessonRows(unittest.TestCase):
    def test_13_source_issues_not_auto_repaired(self):
        r = lesson13()
        self.assertEqual(r['rows'],9)
        self.assertEqual(r['duplicate_ids'],['ORD-104'])
        self.assertEqual(r['invalid_dates'],[['ORD-105','ReceivedDate','2026-10-32']])
        self.assertEqual(r['missing_region_or_promise'],['ORD-107'])
        self.assertEqual(r['completion_after_cutoff'],['ORD-103'])

    def test_14_completion_date_cohort(self):
        r = lesson14()
        self.assertEqual(r['completed_ids'],['O101','O102','O103'])
        self.assertEqual(r['eligible_ids'],['O101','O102'])
        self.assertEqual(r['on_time_ids'],['O101'])
        self.assertEqual(r['rate'],'1/2')
        self.assertEqual(r['completed_undated'],['O104'])
        self.assertEqual(r['weekly_missing_promise'],['O103'])
        self.assertEqual(r['open_ids'],['O106','O107','O108'])
        self.assertEqual(r['overdue_ids'],['O106'])
        self.assertEqual(r['open_missing_promise'],['O108'])
        self.assertEqual(r['gaps'],{'completed_orders':'-1','on_time_percentage_points':'-35','backlog_above_limit_orders':'1'})

    def test_14_mismatched_or_duplicate_target_blocks_variances(self):
        rows = block(resource(14), 'Metric,Period,Population,TargetValue,Unit,Direction', ',')
        self.assertEqual(lesson14_targets(rows)['OnTimeRate'], Fraction(85,100))
        for field,value in [('Period','wrong week'),('Population','all orders'),('Unit','orders'),
                            ('Direction','at most'),('TargetValue','85')]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                changed = deepcopy(rows); changed[1][field] = value
                lesson14_targets(changed)
        with self.assertRaises(ValueError):
            lesson14_targets(rows + [rows[0]])
        with self.assertRaises(ValueError):
            lesson14_targets(rows[:-1])

    def test_15_intake_date_cohort_not_lesson14(self):
        r = lesson15()
        self.assertEqual(r['row_flags'],[1,0,1,None,None,None,None,None,None,1])
        self.assertEqual((r['completed_intake_cohort'],r['eligible'],r['on_time'],r['rate']),(6,4,3,'3/4'))
        self.assertEqual(r['excluded_completed_ids'],['1004','1005'])
        self.assertEqual(r['open_count'],4)
        self.assertEqual(r['overdue_ids'],['1007','1008'])
        self.assertEqual(r['open_without_due'],0)
        self.assertEqual(r['wrong_scratch_rate'],'1/2')

    def test_16_mix_and_change_units(self):
        r = lesson16()
        self.assertEqual(r['rates'],['9/10','93/100','1/2'])
        self.assertEqual(r['points'],'3')
        self.assertEqual(r['relative_change'],'1/30')
        self.assertEqual(r['mixed_service_rate'],'103/120')
        self.assertIsNone(r['relative_from_zero'])

    def test_17_counts_not_cause(self):
        r = lesson17()
        self.assertEqual(r['North']['rate'],'9/10')
        self.assertEqual(r['South'],{'period':'Oct 12-18, 2026','eligible':10,'on_time':6,'rate':'3/5'})
        self.assertEqual(r['south_minus_north_points'],'-30')
        self.assertEqual(r['cause'],'not established; staffing records absent')

    def test_rate_zero_vs_undefined_and_invalid(self):
        self.assertIsNone(checked_rate(0,0))
        self.assertEqual(checked_rate(5,0),0)
        self.assertIsNone(relative_change(Fraction(0),Fraction(1,20)))
        self.assertIsNone(relative_change(None,Fraction(1,20)))
        for d,n in [(0,1),(4,5),(-1,0),(3,1.5),(True,1),(4,-1)]:
            with self.subTest(d=d,n=n), self.assertRaises(ValueError):
                checked_rate(d,n)


class M3Inputs(unittest.TestCase):
    def test_actual_xlsx_rows_and_cohorts(self):
        r = m3_metrics(m3_rows())
        self.assertEqual(r['status'],'local_rows_only')
        self.assertEqual(r['cohorts']['current'],{'received':6,'completed':5,'on_time':3,'late':2,'pending':1,'rate':'3/5'})
        self.assertEqual(r['cohorts']['prior'],{'received':6,'completed':5,'on_time':4,'late':1,'pending':1,'rate':'4/5'})

    def test_bad_input_blocks_both_metrics_without_mutating_original(self):
        original = m3_rows()
        cases = [('OrderID',101,'duplicate_id'),('OrderID',None,'invalid_id'),
                 ('OrderID',101.5,'invalid_id'),('OrderID',True,'invalid_id'),
                 ('OrderDate','2026-10-32','invalid_or_out_of_scope_date'),
                 ('OrderDate','2026-10-19','invalid_or_out_of_scope_date'),
                 ('OrderDate','20261012','invalid_or_out_of_scope_date'),
                 ('OrderDate',None,'invalid_or_out_of_scope_date'),
                 ('StatusAtWeekEnd','Complete','invalid_status'),
                 ('OnTime',None,'completed_flag_unknown'),('OnTime','yes','completed_flag_unknown'),
                 ('OnTime','Unknown','completed_flag_unknown')]
        for field,value,code in cases:
            with self.subTest(field=field,value=value):
                rows = deepcopy(original); rows[6][field] = value
                report = m3_metrics(rows)
                self.assertEqual(report['status'],'blocked_input_quality')
                self.assertIsNone(report['cohorts'])
                self.assertIn(code,[issue[1] for issue in report['issues']])
        rows=deepcopy(original);rows[11]['OnTime']='No'
        self.assertIn('pending_flag_must_be_blank',[i[1] for i in m3_metrics(rows)['issues']])
        self.assertEqual(m3_metrics(original)['status'],'local_rows_only')
        self.assertEqual(m3_metrics([])['status'],'blocked_input_quality')

    def test_zero_completions_and_true_zero_are_distinct(self):
        rows=m3_rows()
        for r in rows[6:]:
            r['StatusAtWeekEnd']='Pending';r['OnTime']=None
        r=m3_metrics(rows)['cohorts']['current']
        self.assertEqual((r['completed'],r['rate']),(0,None))
        for r in rows[6:11]:
            r['StatusAtWeekEnd']='Completed';r['OnTime']='No'
        self.assertEqual(m3_metrics(rows)['cohorts']['current']['rate'],'0')

    def test_no_socket_calls(self):
        with patch('socket.socket',side_effect=AssertionError('offline only')) as sock:
            m3_metrics(m3_rows()); lesson13(); lesson14(); lesson15(); lesson16(); lesson17()
            sock.assert_not_called()


if __name__ == '__main__':
    unittest.main()
