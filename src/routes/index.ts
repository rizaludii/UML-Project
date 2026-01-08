import { Router } from 'express';
import StudentController from '../controllers/studentController';
import CourseController from '../controllers/courseController';

const router = Router();
const studentController = new StudentController();
const courseController = new CourseController();

export function setRoutes(app) {
    router.get('/students', studentController.getAllStudents.bind(studentController));
    router.get('/students/:id', studentController.getStudentById.bind(studentController));
    router.post('/students', studentController.createStudent.bind(studentController));
    router.put('/students/:id', studentController.updateStudent.bind(studentController));

    router.get('/courses', courseController.getAllCourses.bind(courseController));
    router.get('/courses/:id', courseController.getCourseById.bind(courseController));
    router.post('/courses', courseController.createCourse.bind(courseController));
    router.put('/courses/:id', courseController.updateCourse.bind(courseController));

    app.use('/api', router);
}