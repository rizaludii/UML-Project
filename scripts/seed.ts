import { StudentRepo } from '../src/repositories/studentRepo';
import { CourseRepo } from '../src/repositories/courseRepo';
import { Student } from '../src/types/index';
import { Course } from '../src/types/index';

const seedDatabase = async () => {
    const studentRepo = new StudentRepo();
    const courseRepo = new CourseRepo();

    const students: Student[] = [
        { id: 1, name: 'John Doe', age: 20, email: 'john.doe@example.com' },
        { id: 2, name: 'Jane Smith', age: 22, email: 'jane.smith@example.com' },
    ];

    const courses: Course[] = [
        { id: 1, title: 'Introduction to Programming', description: 'Learn the basics of programming.', credits: 3 },
        { id: 2, title: 'Database Systems', description: 'An overview of database systems.', credits: 4 },
    ];

    for (const student of students) {
        await studentRepo.save(student);
    }

    for (const course of courses) {
        await courseRepo.save(course);
    }

    console.log('Database seeded successfully!');
};

seedDatabase().catch(err => {
    console.error('Error seeding database:', err);
});